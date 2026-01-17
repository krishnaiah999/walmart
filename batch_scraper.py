"""
Batch Walmart Product Scraper

Scrapes multiple search queries across multiple pages and exports to Excel.
Uses asyncio and aiohttp for concurrent requests.
"""

import json
import re
import asyncio
from pathlib import Path
from datetime import datetime
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import pandas as pd
from products_scraping import WalmartProductScraper, ScraperConfig, SearchQueryParams

# Async HTTP client
try:
    import aiohttp
    import aiofiles
    HAS_AIOHTTP = True
except ImportError:
    HAS_AIOHTTP = False
    print("⚠️  aiohttp not installed. Install with: pip install aiohttp aiofiles")
    print("   Using synchronous requests as fallback.")


@dataclass
class BatchConfig:
    """Configuration for batch scraping operations."""
    queries: List[str] = field(default_factory=list)
    pages_per_query: int = 3
    max_concurrent_requests: int = 5
    output_dir: Path = field(default_factory=lambda: Path("output"))
    timeout: int = 30
    max_retries: int = 3


async def async_search_page(
    session: aiohttp.ClientSession,
    query: str,
    page: int,
    cookies: Dict[str, str],
    headers: Dict[str, str],
    base_url: str,
    timeout: int = 30
) -> tuple[str, int, List[Dict[str, Any]]]:
    """
    Async function to search for a single page using aiohttp.
    
    Args:
        session: aiohttp ClientSession
        query: Search query string
        page: Page number
        cookies: HTTP cookies
        headers: HTTP headers
        base_url: API base URL
        timeout: Request timeout
        
    Returns:
        Tuple of (query, page, products_list)
    """
    from products_scraping import SearchQueryParams, WalmartProductScraper
    import json
    from urllib.parse import quote
    
    try:
        scraper = WalmartProductScraper()
        search_params = SearchQueryParams(query=query, page=page)
        
        # Build request parameters (using sync method for now)
        params = scraper._build_request_params(search_params)
        headers_updated = scraper._update_headers_for_query(search_params)
        
        # Update referer URL in headers
        query_encoded = quote(query)
        referer_url = f"https://www.walmart.com/search?q={query_encoded}&page={page}&affinityOverride=default"
        headers_updated["referer"] = referer_url
        headers_updated["wm_page_url"] = referer_url
        headers_updated["wm_qos.correlation_id"] = f"UXu-njYCPXNmhC8j8wY_lb1XJdcfuy2kRaJk"
        
        # Make async request with aiohttp
        async with session.get(
            base_url,
            params=params,
            headers=headers_updated,
            cookies=cookies,
            timeout=aiohttp.ClientTimeout(total=timeout)
        ) as response:
            if response.status == 200:
                data = await response.json()
                
                # Check for API errors
                if "errors" in data:
                    error_messages = [e.get("message", "Unknown error") for e in data["errors"]]
                    print(f"  ✗ API errors for '{query}' page {page}: {error_messages}")
                    return (query, page, [])
                
                # Extract products using sync method (extraction is fast, doesn't need async)
                products = scraper.extract_products(data)
                
                # Add metadata
                for product in products:
                    if isinstance(product, dict):
                        product["search_query"] = query
                        product["page_number"] = page
                
                return (query, page, products)
            else:
                print(f"  ✗ Error {response.status} for '{query}' page {page}")
                return (query, page, [])
    except asyncio.TimeoutError:
        print(f"  ✗ Timeout for '{query}' page {page}")
        return (query, page, [])
    except Exception as e:
        print(f"  ✗ Error for '{query}' page {page}: {str(e)}")
        return (query, page, [])


async def async_scrape_batch(
    queries: List[str],
    pages_per_query: int = 3,
    output_dir: Path = Path("output"),
    max_concurrent: int = 5
) -> List[Dict[str, Any]]:
    """
    Async batch scraping with concurrent requests using asyncio and aiohttp.
    
    Args:
        queries: List of search query strings
        pages_per_query: Number of pages to scrape per query (default: 3)
        output_dir: Output directory for results
        max_concurrent: Maximum concurrent requests (default: 5)
        
    Returns:
        List of all extracted products
    """
    if not HAS_AIOHTTP:
        # Fallback to sync version
        return scrape_batch_sync(queries, pages_per_query, output_dir)
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Initialize scraper for config
    scraper = WalmartProductScraper(config=ScraperConfig(output_dir=output_dir))
    
    print("=" * 70)
    print("WALMART BATCH PRODUCT SCRAPER (ASYNC)")
    print("=" * 70)
    print(f"Queries: {', '.join(queries)}")
    print(f"Pages per query: {pages_per_query}")
    print(f"Max concurrent requests: {max_concurrent}")
    print(f"Output directory: {output_dir.absolute()}")
    print("=" * 70)
    print()
    
    # Create semaphore to limit concurrent requests
    semaphore = asyncio.Semaphore(max_concurrent)
    
    # Create aiohttp connector with cookie jar
    jar = aiohttp.CookieJar()
    for name, value in scraper.cookies.items():
        jar.update_cookies({name: value})
    
    async def bounded_search(session, query, page):
        """Bounded search with semaphore."""
        async with semaphore:
            return await async_search_page(
                session,
                query,
                page,
                scraper.cookies,
                scraper.headers,
                scraper.config.base_url,
                scraper.config.timeout
            )
    
    # Create all tasks and execute concurrently
    tasks = []
    connector = aiohttp.TCPConnector(limit=max_concurrent)
    async with aiohttp.ClientSession(cookie_jar=jar, connector=connector) as session:
        for query in queries:
            for page in range(1, pages_per_query + 1):
                task = bounded_search(session, query, page)
                tasks.append(task)
        
        # Execute all tasks concurrently
        print(f"Starting {len(tasks)} concurrent requests...")
        results = await asyncio.gather(*tasks, return_exceptions=True)
    
    # Process results
    all_products = []
    query_counts = {query: 0 for query in queries}
    
    for result in results:
        if isinstance(result, Exception):
            print(f"  ✗ Task failed: {str(result)}")
            continue
        
        query, page, products = result
        all_products.extend(products)
        query_counts[query] += len(products)
        if products:
            print(f"  ✓ '{query}' page {page}: {len(products)} products")
    
    # Print summary
    print("\n" + "=" * 70)
    print("SCRAPING SUMMARY")
    print("=" * 70)
    for query, count in query_counts.items():
        print(f"  '{query}': {count} products")
    print(f"  TOTAL: {len(all_products)} products")
    print("=" * 70)
    
    # Export to Excel (sync operation, fast enough)
    if all_products:
        export_to_excel_sync(all_products, output_dir)
    
    return all_products


def export_to_excel_sync(products: List[Dict[str, Any]], output_dir: Path):
    """Export products to Excel (synchronous - fast enough for this use case)."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    excel_path = output_dir / f"walmart_batch_scrape_{timestamp}.xlsx"
    
    print(f"\nExporting to Excel: {excel_path}")
    print("-" * 70)
    
    try:
        # Flatten nested structures for Excel
        flattened_products = []
        for product in products:
            flattened = flatten_product(product)
            flattened_products.append(flattened)
        
        # Create DataFrame
        df = pd.DataFrame(flattened_products)
        
        # Sanitize column names for Excel
        df.columns = [re.sub(r'[\[\]<>:?/\\*"]', '_', str(col))[:31] for col in df.columns]
        
        # Export to Excel with formatting
        with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name='Products')
            
            # Auto-adjust column widths
            worksheet = writer.sheets['Products']
            from openpyxl.utils import get_column_letter
            
            for idx, col in enumerate(df.columns, 1):
                try:
                    max_length = max(
                        df[col].astype(str).map(len).max(),
                        len(str(col))
                    )
                    adjusted_width = min(max_length + 2, 50)
                    col_letter = get_column_letter(idx)
                    worksheet.column_dimensions[col_letter].width = adjusted_width
                except Exception:
                    pass
        
        print(f"✓ Excel file saved: {excel_path}")
        print(f"  Rows: {len(df)}")
        print(f"  Columns: {len(df.columns)}")
        print(f"  File size: {excel_path.stat().st_size / 1024 / 1024:.2f} MB")
        
    except Exception as e:
        print(f"✗ Error exporting to Excel: {str(e)}")
        import traceback
        traceback.print_exc()


def scrape_batch_sync(queries: list, pages_per_query: int = 3, output_dir: Path = Path("output")):
    """
    Synchronous batch scraping (fallback if aiohttp not available).
    
    Args:
        queries: List of search query strings
        pages_per_query: Number of pages to scrape per query (default: 3)
        output_dir: Output directory for results
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Initialize scraper
    config = ScraperConfig(
        output_dir=output_dir,
        save_json=False,
        save_csv=False,
    )
    scraper = WalmartProductScraper(config=config)
    
    all_products = []
    
    print("=" * 70)
    print("WALMART BATCH PRODUCT SCRAPER (SYNC)")
    print("=" * 70)
    print(f"Queries: {', '.join(queries)}")
    print(f"Pages per query: {pages_per_query}")
    print(f"Output directory: {output_dir.absolute()}")
    print("=" * 70)
    print()
    
    # Process each query
    for query_idx, query in enumerate(queries, 1):
        print(f"\n[{query_idx}/{len(queries)}] Processing query: '{query}'")
        print("-" * 70)
        
        query_products = []
        
        # Process each page
        for page in range(1, pages_per_query + 1):
            print(f"  Page {page}/{pages_per_query}...", end=" ", flush=True)
            
            try:
                search_params = SearchQueryParams(query=query, page=page)
                response_data = scraper.search(search_params)
                products = scraper.extract_products(response_data)
                
                # Add query and page info to each product
                for product in products:
                    if isinstance(product, dict):
                        product["search_query"] = query
                        product["page_number"] = page
                
                query_products.extend(products)
                print(f"✓ Found {len(products)} products")
                
            except Exception as e:
                print(f"✗ Error: {str(e)}")
                continue
        
        print(f"  Total products for '{query}': {len(query_products)}")
        all_products.extend(query_products)
    
    print("\n" + "=" * 70)
    print(f"TOTAL PRODUCTS SCRAPED: {len(all_products)}")
    print("=" * 70)
    
    # Export to Excel
    if all_products:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        excel_path = output_dir / f"walmart_batch_scrape_{timestamp}.xlsx"
        
        print(f"\nExporting to Excel: {excel_path}")
        print("-" * 70)
        
        try:
            # Flatten nested structures for Excel
            flattened_products = []
            for product in all_products:
                flattened = flatten_product(product)
                flattened_products.append(flattened)
            
            # Create DataFrame
            df = pd.DataFrame(flattened_products)
            
            # Sanitize column names for Excel (remove invalid characters)
            df.columns = [re.sub(r'[\[\]<>:?/\\*"]', '_', str(col))[:31] for col in df.columns]
            
            # Export to Excel with formatting
            with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Products')
                
                # Auto-adjust column widths
                worksheet = writer.sheets['Products']
                from openpyxl.utils import get_column_letter
                
                for idx, col in enumerate(df.columns, 1):
                    try:
                        max_length = max(
                            df[col].astype(str).map(len).max(),
                            len(str(col))
                        )
                        # Limit max width to 50 characters
                        adjusted_width = min(max_length + 2, 50)
                        col_letter = get_column_letter(idx)
                        worksheet.column_dimensions[col_letter].width = adjusted_width
                    except Exception:
                        pass  # Skip if column width adjustment fails
            
            print(f"✓ Excel file saved: {excel_path}")
            print(f"  Rows: {len(df)}")
            print(f"  Columns: {len(df.columns)}")
            print(f"  File size: {excel_path.stat().st_size / 1024 / 1024:.2f} MB")
            
        except ImportError:
            print("✗ Error: openpyxl not installed. Install with: pip install openpyxl")
            # Fallback to CSV
            csv_path = output_dir / f"walmart_batch_scrape_{timestamp}.csv"
            df = pd.DataFrame(flattened_products)
            df.to_csv(csv_path, index=False, encoding='utf-8')
            print(f"  Saved as CSV instead: {csv_path}")
        
        except Exception as e:
            print(f"✗ Error exporting to Excel: {str(e)}")
            import traceback
            traceback.print_exc()
    else:
        print("\n⚠ No products were extracted.")
    
    return all_products


def scrape_batch(queries: list, pages_per_query: int = 3, output_dir: Path = Path("output")):
    """
    Main entry point for batch scraping - uses async if available, sync otherwise.
    
    Args:
        queries: List of search query strings
        pages_per_query: Number of pages to scrape per query (default: 3)
        output_dir: Output directory for results
    """
    if HAS_AIOHTTP:
        # Use async version
        return asyncio.run(async_scrape_batch(queries, pages_per_query, output_dir))
    else:
        # Fallback to sync version
        return scrape_batch_sync(queries, pages_per_query, output_dir)


def flatten_product(product: dict, parent_key: str = "", sep: str = "_") -> dict:
    """
    Flatten nested dictionary for Excel export.
    
    Args:
        product: Product dictionary (may contain nested structures)
        parent_key: Parent key prefix for nested keys
        sep: Separator for flattened keys
        
    Returns:
        Flattened dictionary
    """
    items = []
    
    for k, v in product.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        
        if isinstance(v, dict):
            # Recursively flatten nested dictionaries
            items.extend(flatten_product(v, new_key, sep=sep).items())
        elif isinstance(v, list) and len(v) > 0:
            # Handle lists - convert to JSON string or flatten if list of dicts
            if isinstance(v[0], dict):
                # If list of dicts, create indexed entries
                for i, item in enumerate(v):
                    if isinstance(item, dict):
                        items.extend(flatten_product(item, f"{new_key}_{i}", sep=sep).items())
                    else:
                        items.append((f"{new_key}_{i}", item))
            else:
                # Simple list - convert to JSON string
                try:
                    items.append((new_key, json.dumps(v, ensure_ascii=False)))
                except (TypeError, ValueError):
                    items.append((new_key, str(v)))
        elif v is None:
            # Skip None values (or include them as empty string)
            items.append((new_key, ""))
        else:
            items.append((new_key, v))
    
    return dict(items)


if __name__ == "__main__":
    # Configuration
    SEARCH_QUERIES = [
        "wireless headphones",
        "smart watches",
        "laptop backpacks",
    ]
    PAGES_PER_QUERY = 3  # Adjust as needed
    
    # Run batch scraping
    products = scrape_batch(
        queries=SEARCH_QUERIES,
        pages_per_query=PAGES_PER_QUERY,
        output_dir=Path("output")
    )
    
    print("\n" + "=" * 70)
    print("BATCH SCRAPING COMPLETE!")
    print("=" * 70)

