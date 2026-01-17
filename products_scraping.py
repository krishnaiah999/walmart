"""
Walmart Product Scraper

A professional, production-ready scraper for Walmart's GraphQL Search API.
Features:
- Async operations with asyncio and aiohttp for concurrent requests
- Type safety with Pydantic models and dataclasses
- Advanced HTTP client with curl_cffi/aiohttp for anti-bot bypass
- Comprehensive error handling and retry logic
- Structured logging with loguru
- Configuration management
- Response parsing and data extraction
- Multiple output formats (JSON, CSV, Excel)
"""

import json
import logging
import asyncio
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
from urllib.parse import quote, urlencode
from datetime import datetime
from dataclasses import dataclass, field, asdict
from functools import wraps

# Async HTTP client
try:
    import aiohttp
    import aiofiles
    HAS_AIOHTTP = True
except ImportError:
    HAS_AIOHTTP = False
    print("⚠️  aiohttp not installed. Install with: pip install aiohttp aiofiles")
    print("   Using synchronous requests as fallback.")

# HTTP libraries with fallbacks
import requests

# Try to use curl_cffi for anti-bot protection, fallback to standard requests
try:
    from curl_cffi import requests as curl_requests
    HAS_CURL_CFFI = True
except ImportError:
    curl_requests = requests
    HAS_CURL_CFFI = False

try:
    from loguru import logger

    # Configure loguru
    logger.remove()
    logger.add(
        "walmart_scraper.log",
        rotation="10 MB",
        retention="7 days",
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    )
    logger.add(
        lambda msg: print(msg, end=""),
        level="INFO",
        format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>",
    )
except ImportError:
    import logging

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%H:%M:%S",
        handlers=[
            logging.FileHandler("walmart_scraper.log"),
            logging.StreamHandler(),
        ],
    )
    logger = logging.getLogger(__name__)
    print("⚠️  loguru not installed. Using standard logging.")
    print("   Install with: pip install loguru")

try:
    from pydantic import BaseModel, Field, field_validator
except ImportError:
    print("❌ pydantic is required. Install with: pip install pydantic")
    raise

try:
    from tenacity import (
        retry,
        stop_after_attempt,
        wait_exponential,
        retry_if_exception_type,
    )
    HAS_TENACITY = True
except ImportError:
    print("⚠️  tenacity not installed. Retry logic will be basic.")
    print("   Install with: pip install tenacity")
    HAS_TENACITY = False

    # Simple retry decorator fallback
    def retry(*args, **kwargs):
        def decorato"""
Walmart Product Scraper

A professional, production-ready scraper for Walmart's GraphQL Search API.
Features:
- Async operations with asyncio and aiohttp for concurrent requests
- Type safety with Pydantic models and dataclasses
- Advanced HTTP client with curl_cffi/aiohttp for anti-bot bypass
- Comprehensive error handling and retry logic
- Structured logging with loguru
- Configuration management
- Response parsing and data extraction
- Multiple output formats (JSON, CSV, Excel)
"""

import json
import logging
import asyncio
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
from urllib.parse import quote, urlencode
from datetime import datetime
from dataclasses import dataclass, field, asdict
from functools import wraps

# Async HTTP client
try:
    import aiohttp
    import aiofiles
    HAS_AIOHTTP = True
except ImportError:
    HAS_AIOHTTP = False
    print("⚠️  aiohttp not installed. Install with: pip install aiohttp aiofiles")
    print("   Using synchronous requests as fallback.")

# HTTP libraries with fallbacks
import requests

# Try to use curl_cffi for anti-bot protection, fallback to standard requests
try:
    from curl_cffi import requests as curl_requests
    HAS_CURL_CFFI = True
except ImportError:
    curl_requests = requests
    HAS_CURL_CFFI = False

try:
    from loguru import logger

    # Configure loguru
    logger.remove()
    logger.add(
        "walmart_scraper.log",
        rotation="10 MB",
        retention="7 days",
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    )
    logger.add(
        lambda msg: print(msg, end=""),
        level="INFO",
        format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>",
    )
except ImportError:
    import logging

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%H:%M:%S",
        handlers=[
            logging.FileHandler("walmart_scraper.log"),
            logging.StreamHandler(),
        ],
    )
    logger = logging.getLogger(__name__)
    print("⚠️  loguru not installed. Using standard logging.")
    print("   Install with: pip install loguru")

try:
    from pydantic import BaseModel, Field, field_validator
except ImportError:
    print("❌ pydantic is required. Install with: pip install pydantic")
    raise

try:
    from tenacity import (
        retry,
        stop_after_attempt,
        wait_exponential,
        retry_if_exception_type,
    )
    HAS_TENACITY = True
except ImportError:
    print("⚠️  tenacity not installed. Retry logic will be basic.")
    print("   Install with: pip install tenacity")
    HAS_TENACITY = False

    # Simple retry decorator fallback
    def retry(*args, **kwargs):
        def decorator(func):
            return func
        return decorator

    def stop_after_attempt(*args):
        return lambda x: x

    def wait_exponential(*args, **kwargs):
        return lambda x: x

    def retry_if_exception_type(*args):
        return lambda x: True


# ============================================================================
# Pydantic Models for Type Safety
# ============================================================================


class ProductPriceInfo(BaseModel):
    """Price information model."""

    price: Optional[float] = None
    currencyUnit: Optional[str] = None
    currencyCode: Optional[str] = None
    amount: Optional[float] = None
    displayAmount: Optional[str] = None
    displayPrice: Optional[str] = None


class ProductCurrentPrice(BaseModel):
    """Current price details."""

    price: Optional[float] = None
    currencyUnit: Optional[str] = None
    currencyCode: Optional[str] = None
    amount: Optional[float] = None
    displayAmount: Optional[str] = None
    displayPrice: Optional[str] = None
    wasPrice: Optional[float] = None
    wasDisplayPrice: Optional[str] = None
    listPrice: Optional[float] = None
    listDisplayPrice: Optional[str] = None
    savingsAmount: Optional[float] = None
    savingsDisplayAmount: Optional[str] = None
    savingsPercent: Optional[float] = None
    unitPrice: Optional[float] = None
    unitDisplayPrice: Optional[str] = None
    unitOfMeasure: Optional[str] = None
    priceType: Optional[str] = None
    rollback: Optional[bool] = None
    clearance: Optional[bool] = None
    specialBuy: Optional[bool] = None
    reducedPrice: Optional[bool] = None
    limitedTimeOffer: Optional[bool] = None


class ProductListPrice(BaseModel):
    """List price details."""

    price: Optional[float] = None
    currencyUnit: Optional[str] = None
    currencyCode: Optional[str] = None
    amount: Optional[float] = None
    displayAmount: Optional[str] = None
    displayPrice: Optional[str] = None


class ProductPriceComparison(BaseModel):
    """Price comparison information."""

    basePrice: Optional[float] = None
    competitorPrice: Optional[float] = None
    competitorDisplayPrice: Optional[str] = None
    matchType: Optional[str] = None


class ProductImageInfo(BaseModel):
    """Image information model."""

    url: Optional[str] = None
    thumbnailUrl: Optional[str] = None
    largeUrl: Optional[str] = None
    mediumUrl: Optional[str] = None
    smallUrl: Optional[str] = None
    altText: Optional[str] = None
    height: Optional[int] = None
    width: Optional[int] = None
    imageId: Optional[str] = None
    primary: Optional[bool] = None


class ProductRating(BaseModel):
    """Product rating information."""

    averageRating: Optional[float] = None
    numberOfReviews: Optional[int] = None
    ratingValue: Optional[float] = None
    ratingCount: Optional[int] = None
    reviewCount: Optional[int] = None
    starRating: Optional[float] = None
    ratingDistribution: Optional[Dict[str, int]] = None


class ProductSeller(BaseModel):
    """Seller information."""

    name: Optional[str] = None
    id: Optional[str] = None
    sellerId: Optional[str] = None
    displayName: Optional[str] = None
    isMarketplace: Optional[bool] = None
    isWalmart: Optional[bool] = None
    fulfillmentType: Optional[str] = None


class ProductBadge(BaseModel):
    """Product badge/promotion information."""

    badgeType: Optional[str] = None
    badgeText: Optional[str] = None
    badgeColor: Optional[str] = None
    iconUrl: Optional[str] = None
    priority: Optional[int] = None


class ProductFulfillmentSummary(BaseModel):
    """Fulfillment summary information."""

    fulfillmentType: Optional[str] = None
    fulfillmentOption: Optional[str] = None
    shippingAvailable: Optional[bool] = None
    pickupAvailable: Optional[bool] = None
    deliveryAvailable: Optional[bool] = None
    twoDayShippingAvailable: Optional[bool] = None
    sameDayDeliveryAvailable: Optional[bool] = None
    storePickupAvailable: Optional[bool] = None
    freeShipping: Optional[bool] = None
    freePickup: Optional[bool] = None
    estimatedDeliveryDays: Optional[int] = None
    estimatedShipDate: Optional[str] = None
    readyToShipNow: Optional[bool] = None


class ProductVariantCriteria(BaseModel):
    """Product variant criteria (size, color, etc.)."""

    name: Optional[str] = None
    value: Optional[str] = None
    displayValue: Optional[str] = None
    type: Optional[str] = None


class ProductSpecification(BaseModel):
    """Product specification/attribute."""

    name: Optional[str] = None
    value: Optional[Any] = None
    displayName: Optional[str] = None
    displayValue: Optional[str] = None


class ProductDimension(BaseModel):
    """Product dimension information."""

    length: Optional[float] = None
    width: Optional[float] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    unit: Optional[str] = None
    dimensionUnit: Optional[str] = None
    weightUnit: Optional[str] = None


class ProductOffer(BaseModel):
    """Product offer/promotion information."""

    offerType: Optional[str] = None
    offerText: Optional[str] = None
    offerValue: Optional[float] = None
    validFrom: Optional[str] = None
    validTo: Optional[str] = None
    terms: Optional[str] = None


class ProductCategory(BaseModel):
    """Product category information."""

    id: Optional[str] = None
    name: Optional[str] = None
    path: Optional[str] = None
    categoryPath: Optional[List[str]] = None
    department: Optional[str] = None
    departmentId: Optional[str] = None


class ProductReviewSummary(BaseModel):
    """Product review summary."""

    totalReviews: Optional[int] = None
    averageRating: Optional[float] = None
    ratingBreakdown: Optional[Dict[str, int]] = None
    verifiedPurchaseCount: Optional[int] = None
    recommendationRate: Optional[float] = None


class ProductAvailability(BaseModel):
    """Product availability information."""

    status: Optional[str] = None
    availabilityStatus: Optional[str] = None
    inStock: Optional[bool] = None
    stockLevel: Optional[str] = None
    availableQuantity: Optional[int] = None
    lowStock: Optional[bool] = None
    outOfStock: Optional[bool] = None
    backorderable: Optional[bool] = None
    preorderable: Optional[bool] = None


class ProductBundleInfo(BaseModel):
    """Product bundle information."""

    isBundle: Optional[bool] = None
    bundleItems: Optional[List[Dict[str, Any]]] = None
    bundlePrice: Optional[float] = None
    bundleSavings: Optional[float] = None


class ProductRelatedInfo(BaseModel):
    """Related product information."""

    relatedItemIds: Optional[List[str]] = None
    frequentlyBoughtTogether: Optional[List[str]] = None
    similarItems: Optional[List[str]] = None
    sponsoredItems: Optional[List[str]] = None


class Product(BaseModel):
    """Comprehensive product model with all possible fields."""

    # Core identifiers
    usItemId: Optional[str] = None
    itemId: Optional[str] = None
    productId: Optional[str] = None
    sku: Optional[str] = None
    upc: Optional[str] = None
    gtin: Optional[str] = None
    modelNumber: Optional[str] = None
    partNumber: Optional[str] = None

    # Basic information
    name: Optional[str] = None
    productName: Optional[str] = None
    displayName: Optional[str] = None
    shortDescription: Optional[str] = None
    longDescription: Optional[str] = None
    description: Optional[str] = None

    # Brand and manufacturer
    brand: Optional[str] = None
    brandName: Optional[str] = None
    manufacturer: Optional[str] = None
    manufacturerName: Optional[str] = None
    manufacturerNumber: Optional[str] = None

    # Pricing information (nested)
    priceInfo: Optional[Dict[str, Any]] = None
    currentPrice: Optional[ProductCurrentPrice] = None
    listPrice: Optional[ProductListPrice] = None
    price: Optional[float] = None
    currency: Optional[str] = None
    currencyUnit: Optional[str] = None
    currencyCode: Optional[str] = None
    displayPrice: Optional[str] = None
    wasPrice: Optional[float] = None
    wasDisplayPrice: Optional[str] = None
    savingsAmount: Optional[float] = None
    savingsDisplayAmount: Optional[str] = None
    savingsPercent: Optional[float] = None
    unitPrice: Optional[float] = None
    unitDisplayPrice: Optional[str] = None
    priceComparison: Optional[ProductPriceComparison] = None
    priceType: Optional[str] = None
    rollback: Optional[bool] = None
    clearance: Optional[bool] = None
    specialBuy: Optional[bool] = None
    reducedPrice: Optional[bool] = None
    limitedTimeOffer: Optional[bool] = None

    # Rating and reviews
    rating: Optional[ProductRating] = None
    averageRating: Optional[float] = None
    numberOfReviews: Optional[int] = None
    reviewCount: Optional[int] = None
    ratingValue: Optional[float] = None
    ratingCount: Optional[int] = None
    reviewSummary: Optional[ProductReviewSummary] = None

    # Images
    image: Optional[ProductImageInfo] = None
    imageInfo: Optional[List[ProductImageInfo]] = None
    primaryImage: Optional[ProductImageInfo] = None
    thumbnailImage: Optional[ProductImageInfo] = None
    images: Optional[List[str]] = None
    imageUrl: Optional[str] = None
    thumbnailUrl: Optional[str] = None
    largeImageUrl: Optional[str] = None

    # URLs
    canonicalUrl: Optional[str] = None
    productUrl: Optional[str] = None
    url: Optional[str] = None
    shareUrl: Optional[str] = None
    mobileUrl: Optional[str] = None

    # Seller information
    seller: Optional[ProductSeller] = None
    sellerName: Optional[str] = None
    sellerId: Optional[str] = None
    isMarketplace: Optional[bool] = None
    isWalmart: Optional[bool] = None

    # Availability
    availability: Optional[ProductAvailability] = None
    availabilityStatus: Optional[str] = None
    inStock: Optional[bool] = None
    stockLevel: Optional[str] = None
    availableQuantity: Optional[int] = None

    # Fulfillment
    fulfillmentSummary: Optional[ProductFulfillmentSummary] = None
    fulfillmentType: Optional[str] = None
    shippingAvailable: Optional[bool] = None
    pickupAvailable: Optional[bool] = None
    deliveryAvailable: Optional[bool] = None
    freeShipping: Optional[bool] = None
    estimatedDeliveryDays: Optional[int] = None

    # Variants
    variantCriteria: Optional[List[ProductVariantCriteria]] = None
    variants: Optional[List[Dict[str, Any]]] = None
    hasVariants: Optional[bool] = None
    variantCount: Optional[int] = None

    # Badges and promotions
    badges: Optional[List[ProductBadge]] = None
    badge: Optional[ProductBadge] = None
    offers: Optional[List[ProductOffer]] = None
    promotions: Optional[List[str]] = None

    # Categories
    category: Optional[ProductCategory] = None
    categoryId: Optional[str] = None
    categoryName: Optional[str] = None
    categoryPath: Optional[List[str]] = None
    department: Optional[str] = None
    departmentId: Optional[str] = None

    # Specifications and attributes
    specifications: Optional[List[ProductSpecification]] = None
    attributes: Optional[Dict[str, Any]] = None
    features: Optional[List[str]] = None
    keyFeatures: Optional[List[str]] = None

    # Dimensions and weight
    dimensions: Optional[ProductDimension] = None
    length: Optional[float] = None
    width: Optional[float] = None
    height: Optional[float] = None
    weight: Optional[float] = None

    # Bundle information
    bundleInfo: Optional[ProductBundleInfo] = None
    isBundle: Optional[bool] = None

    # Related products
    relatedInfo: Optional[ProductRelatedInfo] = None

    # Additional metadata
    isNew: Optional[bool] = None
    isBestSeller: Optional[bool] = None
    isFeatured: Optional[bool] = None
    isSponsored: Optional[bool] = None
    isTwoDayShipping: Optional[bool] = None
    isPickupToday: Optional[bool] = None
    isOnlineOnly: Optional[bool] = None
    isStoreOnly: Optional[bool] = None

    # Timestamps
    releaseDate: Optional[str] = None
    lastUpdated: Optional[str] = None
    createdAt: Optional[str] = None

    # Additional fields (catch-all for any other fields)
    additionalData: Optional[Dict[str, Any]] = None

    class Config:
        extra = "allow"  # Allow extra fields not defined in the model


class SearchQueryParams(BaseModel):
    """Search query parameters model with validation."""

    query: str = Field(..., description="Search query string")
    page: int = Field(default=1, ge=1, description="Page number (1-indexed)")
    sort: str = Field(default="best_match", description="Sort order")
    page_size: int = Field(default=40, ge=1, le=40, alias="ps")
    cat_id: str = Field(default="", description="Category ID filter")
    facet: str = Field(default="", description="Facet filter")
    min_price: Optional[str] = Field(default=None, description="Minimum price")
    max_price: Optional[str] = Field(default=None, description="Maximum price")

    @field_validator("query")
    @classmethod
    def validate_query(cls, v: str) -> str:
        """Validate and sanitize search query."""
        if not v or not v.strip():
            raise ValueError("Search query cannot be empty")
        return v.strip()

    class Config:
        populate_by_name = True


class ScraperConfig(BaseModel):
    """Configuration model for the scraper."""

    base_url: str = Field(
        default="https://www.walmart.com/orchestra/snb/graphql/Search/194101a266fb3ec558070023b0eeb304f624c645345ca16966a27551f3aae693/search",
        description="Walmart GraphQL endpoint URL",
    )
    timeout: int = Field(default=30, ge=1, description="Request timeout in seconds")
    max_retries: int = Field(default=3, ge=1, le=10, description="Maximum retry attempts")
    retry_backoff: float = Field(
        default=1.5, ge=1.0, description="Exponential backoff multiplier"
    )
    user_agent: str = Field(
        default="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
        description="User agent string",
    )
    output_dir: Path = Field(
        default_factory=lambda: Path("output"), description="Output directory for results"
    )
    save_json: bool = Field(default=True, description="Save results as JSON")
    save_csv: bool = Field(default=False, description="Save results as CSV")


# ============================================================================
# Custom Exceptions
# ============================================================================


class ScraperException(Exception):
    """Base exception for scraper errors."""

    pass


class APIError(ScraperException):
    """Raised when API returns an error response."""

    def __init__(self, status_code: int, message: str, errors: Optional[List] = None):
        self.status_code = status_code
        self.message = message
        self.errors = errors or []
        super().__init__(f"API Error {status_code}: {message}")


class RateLimitError(ScraperException):
    """Raised when rate limit is exceeded."""

    pass


# ============================================================================
# Walmart Scraper Class
# ============================================================================


class WalmartProductScraper:
    """
    Professional Walmart product scraper with advanced features.

    Features:
    - Automatic retry with exponential backoff
    - Anti-bot protection with curl_cffi
    - Type-safe configuration and parameters
    - Comprehensive error handling
    - Structured logging
    - Multiple output formats
    """

    def __init__(
        self,
        config: Optional[ScraperConfig] = None,
        cookies: Optional[Dict[str, str]] = None,
        headers: Optional[Dict[str, str]] = None,
    ):
        """
        Initialize the scraper.

        Args:
            config: Scraper configuration (uses defaults if not provided)
            cookies: HTTP cookies dictionary
            headers: HTTP headers dictionary
        """
        self.config = config or ScraperConfig()
        self.cookies = cookies or self._default_cookies()
        self.headers = headers or self._default_headers()

        # Ensure output directory exists
        self.config.output_dir.mkdir(parents=True, exist_ok=True)

        logger.info(f"Walmart Product Scraper initialized")
        logger.info(f"Output directory: {self.config.output_dir.absolute()}")

    @staticmethod
    def _default_cookies() -> Dict[str, str]:
        """Get default cookies."""
        return {
            "_pxvid": "26c575c2-ed41-11f0-959b-b65c97ed0ecf",
            "adblocked": "false",
            "ACID": "a318bc3c-31ad-48ff-a101-cba67bf10fc5",
            "_m": "9",
            "hasACID": "true",
            "abqme": "true",
            "vtc": "S-puFtuCr3rcpLg2Vxyti4",
            "_pxhd": "1e62cd98676bbe13554c8f7362d086f265753ab1744b3fcd0489d53e9d4cec6e:26c575c2-ed41-11f0-959b-b65c97ed0ecf",
            "io_id": "63eb1763-d1af-4e00-a4f6-1b4ddabe321a",
            "isoLoc": "IN_TN_t3",
            "pxcts": "bd3a5ed4-edef-11f0-bc08-0eecd02a0c7b",
            "_intlbu": "false",
            "_shcc": "US",
            "assortmentStoreId": "3081",
            "hasLocData": "1",
            "xpth": "x-o-mart%2BB2C~x-o-mverified%2Bfalse",
            "xpa": "E1bBU|Nhde5|O8qqV|TCS94|fdm-7|jM1ax|lHJlk|lT3eI",
            "exp-ck": "E1bBU1Nhde51O8qqV1TCS941fdm-71lT3eI1",
            "bstc": "QezrhzehCEeXBu2EO13QQM",
            "xpm": "1%2B1768027439%2BS-puFtuCr3rcpLg2Vxyti4~%2B0",
            "userAppVersion": "usweb-1.235.0-5ca673ec46a30eba5092bca21cfbc320fd9e191a-O71857r",
            "_astc": "e2f9c12c2f34ea597e2e2e07ebc6b000",
            "dimensionData": "927",
            "AID": "wmlspartner=0:reflectorid=0000000000000000000000:lastupd=1768027587003",
        }

    def _default_headers(self) -> Dict[str, str]:
        """Get default headers matching working get_response.py."""
        return {
            "accept": "application/json",
            "accept-language": "en-US",
            "content-type": "application/json",
            "dnt": "1",
            "downlink": "10",
            "dpr": "1",
            "priority": "u=1, i",
            "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Linux"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "tenant-id": "elh9ie",
            "user-agent": self.config.user_agent,
            "wm_mp": "true",
            "x-apollo-operation-name": "Search",
            "x-enable-server-timing": "1",
            "x-latency-trace": "1",
            "x-o-bu": "WALMART-US",
            "x-o-ccm": "server",
            "x-o-gql-query": "query Search",
            "x-o-mart": "B2C",
            "x-o-platform": "rweb",
            "x-o-platform-version": "usweb-1.235.0-5ca673ec46a30eba5092bca21cfbc320fd9e191a-O71857r",
            "x-o-segment": "oaoh",
        }

    def _build_request_params(self, search_params: SearchQueryParams) -> Dict[str, str]:
        """Build GraphQL request parameters matching Walmart's API structure."""
        
        # Build the complete variables dict matching the working get_response.py structure
        # All fields must be INSIDE the variables JSON string
        variables = {
            "id": "",
            "affinityOverride": "default",
            "dealsId": "",
            "query": search_params.query,
            "nudgeContext": "",
            "page": search_params.page,
            "prg": "desktop",
            "catId": search_params.cat_id or "",
            "facet": search_params.facet or "",
            "sort": search_params.sort,
            "rawFacet": "",
            "seoPath": "",
            "ps": search_params.page_size,
            "limit": search_params.page_size,
            "ptss": "",
            "trsp": "",
            "beShelfId": "",
            "recall_set": "",
            "module_search": "",
            "min_price": search_params.min_price or "",
            "max_price": search_params.max_price or "",
            "storeSlotBooked": "",
            "additionalQueryParams": {
                "hidden_facet": None,
                "translation": None,
                "isMoreOptionsTileEnabled": True,
                "isGenAiEnabled": True,
                "rootDimension": "",
                "altQuery": "",
                "selectedFilter": "",
                "neuralSearchSeeAll": False,
                "isModuleArrayReq": False,
                "isLMPBrowsePage": False,
            },
            "searchArgs": {
                "query": search_params.query,
                "cat_id": search_params.cat_id or "",
                "prg": "desktop",
                "facet": search_params.facet or "",
            },
            "ffAwareSearchOptOut": False,
            "enableDesktopHighlights": False,
            "enableVolumePricing": False,
            "enableCopyBlock": True,
            "enableVariantCount": False,
            "enableSlaBadgeV2": False,
            "fitmentFieldParams": {
                "powerSportEnabled": True,
                "dynamicFitmentEnabled": True,
                "extendedAttributesEnabled": True,
                "fuelTypeEnabled": True,
            },
            "fitmentSearchParams": {
                "id": "",
                "affinityOverride": "default",
                "dealsId": "",
                "query": search_params.query,
                "nudgeContext": "",
                "page": search_params.page,
                "prg": "desktop",
                "catId": search_params.cat_id or "",
                "facet": search_params.facet or "",
                "sort": search_params.sort,
                "rawFacet": "",
                "seoPath": "",
                "ps": search_params.page_size,
                "limit": search_params.page_size,
                "ptss": "",
                "trsp": "",
                "beShelfId": "",
                "recall_set": "",
                "module_search": "",
                "min_price": search_params.min_price or "",
                "max_price": search_params.max_price or "",
                "storeSlotBooked": "",
                "additionalQueryParams": {
                    "hidden_facet": None,
                    "translation": None,
                    "isMoreOptionsTileEnabled": True,
                    "isGenAiEnabled": True,
                    "rootDimension": "",
                    "altQuery": "",
                    "selectedFilter": "",
                    "neuralSearchSeeAll": False,
                    "isModuleArrayReq": False,
                    "isLMPBrowsePage": False,
                },
                "searchArgs": {
                    "query": search_params.query,
                    "cat_id": search_params.cat_id or "",
                    "prg": "desktop",
                    "facet": search_params.facet or "",
                },
                "ffAwareSearchOptOut": False,
                "enableDesktopHighlights": False,
                "enableVolumePricing": False,
                "enableCopyBlock": True,
                "enableVariantCount": False,
                "enableSlaBadgeV2": False,
                "cat_id": "",
                "_be_shelf_id": "",
            },
            "searchParams": {
                "id": "",
                "affinityOverride": "default",
                "dealsId": "",
                "query": search_params.query,
                "nudgeContext": "",
                "page": search_params.page,
                "prg": "desktop",
                "catId": search_params.cat_id or "",
                "facet": search_params.facet or "",
                "sort": search_params.sort,
                "rawFacet": "",
                "seoPath": "",
                "ps": search_params.page_size,
                "limit": search_params.page_size,
                "ptss": "",
                "trsp": "",
                "beShelfId": "",
                "recall_set": "",
                "module_search": "",
                "min_price": search_params.min_price or "",
                "max_price": search_params.max_price or "",
                "storeSlotBooked": "",
                "additionalQueryParams": {
                    "hidden_facet": None,
                    "translation": None,
                    "isMoreOptionsTileEnabled": True,
                    "isGenAiEnabled": True,
                    "rootDimension": "",
                    "altQuery": "",
                    "selectedFilter": "",
                    "neuralSearchSeeAll": False,
                    "isModuleArrayReq": False,
                    "isLMPBrowsePage": False,
                },
                "searchArgs": {
                    "query": search_params.query,
                    "cat_id": search_params.cat_id or "",
                    "prg": "desktop",
                    "facet": search_params.facet or "",
                },
                "ffAwareSearchOptOut": False,
                "enableDesktopHighlights": False,
                "enableVolumePricing": False,
                "enableCopyBlock": True,
                "enableVariantCount": False,
                "enableSlaBadgeV2": False,
                "cat_id": "",
                "_be_shelf_id": "",
            },
            "enableFashionTopNav": False,
            "enableUnifiedSchema": False,
            "version": "v1",
            "enableRelatedSearches": True,
            "enablePortableFacets": True,
            "enableFacetCount": True,
            "fetchMarquee": True,
            "fetchSkyline": True,
            "fetchGallery": False,
            "fetchSbaTop": True,
            "fetchSBAV1": True,
            "fungibilityEnabled": False,
            "enableAdsPromoData": False,
            "fetchDac": True,
            "tenant": "WM_GLASS",
            "enableMultiSave": False,
            "enableInStoreShelfMessage": False,
            "enableSellerType": False,
            "enableItemRank": False,
            "enableOptimisticWeightUpdate": False,
            "enableAdditionalSearchDepartmentAnalytics": True,
            "enableFulfillmentTagsEnhacements": False,
            "enableRxDrugScheduleModal": False,
            "enablePromoData": True,
            "enableSignInToSeePrice": False,
            "enablePromotionMessages": False,
            "enableItemLimits": False,
            "enableCanAddToList": False,
            "enableIsFreeWarranty": False,
            "enableShopSimilarBottomSheet": False,
            "adsParams": {
                "fungibilityEnabled": False,
            },
            "pageType": "SearchPage",
        }

        # Build params with variables as JSON string (matching working get_response.py)
        params_dict = {
            "variables": json.dumps(variables, separators=(',', ':')),  # Compact JSON
        }
        
        return params_dict

    def _update_headers_for_query(self, search_params: SearchQueryParams) -> Dict[str, str]:
        """Update headers with query-specific values matching working get_response.py."""
        query_encoded = quote(search_params.query)
        referer_url = f"https://www.walmart.com/search?q={query_encoded}&page={search_params.page}&affinityOverride=default"

        headers = self.headers.copy()
        headers["referer"] = referer_url
        headers["wm_page_url"] = referer_url
        headers["wm_qos.correlation_id"] = f"UXu-njYCPXNmhC8j8wY_lb1XJdcfuy2kRaJk"  # Use consistent correlation ID
        
        # Add optional headers if needed (from working get_response.py)
        # baggage, traceparent, x-o-correlation-id, wm-client-traceid can be added if needed

        return headers

    def _make_request(
        self, params: Dict[str, str], headers: Dict[str, str]
    ) -> requests.Response:
        """
        Make HTTP request with retry logic.

        Args:
            params: Request parameters
            headers: Request headers

        Returns:
            Response object

        Raises:
            APIError: If API returns an error
            RateLimitError: If rate limited
        """
        import time

        max_attempts = self.config.max_retries
        for attempt in range(1, max_attempts + 1):
            try:
                logger.debug(f"Making request to {self.config.base_url} (attempt {attempt}/{max_attempts})")

                # Build request kwargs (matching working get_response.py)
                request_kwargs = {
                    "url": self.config.base_url,
                    "params": params,
                    "headers": headers,
                    "cookies": self.cookies,
                    "timeout": self.config.timeout,
                }

                # Only use impersonate if curl_cffi is available (optional for anti-bot)
                if HAS_CURL_CFFI:
                    request_kwargs["impersonate"] = "chrome110"

                # Use standard requests (as in working get_response.py)
                # curl_cffi is optional for additional anti-bot protection
                response = curl_requests.get(**request_kwargs)

                # Check for rate limiting (429)
                if response.status_code == 429:
                    if attempt < max_attempts:
                        wait_time = self.config.retry_backoff ** attempt
                        logger.warning(f"Rate limited (429), waiting {wait_time:.1f}s before retry...")
                        time.sleep(wait_time)
                        continue
                    raise RateLimitError("Rate limit exceeded after retries")

                # Check for API-level errors in response BEFORE raising for status
                try:
                    data = response.json()
                    if "errors" in data:
                        error_messages = [e.get("message", "Unknown error") for e in data["errors"]]
                        logger.error(f"API errors: {error_messages}")

                        # Check for rate limit in error messages
                        if any(
                            "403" in str(e) or "rate limit" in str(e).lower() or "429" in str(e)
                            for e in error_messages
                        ):
                            if attempt < max_attempts:
                                wait_time = self.config.retry_backoff ** attempt
                                logger.warning(f"Rate limit detected in errors, waiting {wait_time:.1f}s before retry...")
                                time.sleep(wait_time)
                                continue
                            raise RateLimitError("Rate limit exceeded after retries")

                        # For non-rate-limit errors, raise immediately with detailed message
                        error_text = "; ".join(error_messages)
                        logger.error(f"API Error {response.status_code}: {error_text}")
                        raise APIError(
                            status_code=response.status_code,
                            message=error_text,
                            errors=data["errors"],
                        )
                except (json.JSONDecodeError, ValueError):
                    # Response is not JSON or parsing failed
                    # Try to get text response for debugging
                    try:
                        error_text = response.text[:500]  # First 500 chars
                        logger.debug(f"Non-JSON response: {error_text}")
                    except:
                        pass

                # Check for other HTTP errors AFTER checking for API-level errors
                if response.status_code >= 400:
                    error_text = f"HTTP {response.status_code}"
                    try:
                        # Try to get response text for better error message
                        text = response.text[:500]
                        if text:
                            error_text += f": {text}"
                    except:
                        pass
                    if attempt < max_attempts and response.status_code >= 500:
                        # Retry on server errors (5xx)
                        wait_time = self.config.retry_backoff ** attempt
                        logger.warning(f"Server error ({response.status_code}), waiting {wait_time:.1f}s before retry...")
                        time.sleep(wait_time)
                        continue
                    # For client errors (4xx), don't retry but provide better error message
                    response.raise_for_status()

                logger.info(f"Request successful: {response.status_code}")
                return response

            except (RateLimitError, APIError):
                # Re-raise rate limit and API errors (they handle their own retries)
                raise
            except Exception as e:
                if attempt < max_attempts:
                    wait_time = self.config.retry_backoff ** attempt
                    logger.warning(f"Request failed (attempt {attempt}/{max_attempts}): {str(e)}")
                    logger.info(f"Retrying in {wait_time:.1f}s...")
                    time.sleep(wait_time)
                    continue
                logger.error(f"Request failed after {max_attempts} attempts: {str(e)}")
                raise ScraperException(f"Request failed after {max_attempts} attempts: {str(e)}") from e

    def search(self, search_params: SearchQueryParams) -> Dict[str, Any]:
        """
        Search for products on Walmart.

        Args:
            search_params: Search parameters

        Returns:
            Parsed response data

        Raises:
            APIError: If API request fails
            ScraperException: For other scraper errors
        """
        logger.info(f"Searching for: '{search_params.query}' (page {search_params.page})")

        # Build request parameters
        params = self._build_request_params(search_params)
        headers = self._update_headers_for_query(search_params)

        # Make request
        try:
            response = self._make_request(params, headers)
            data = response.json()

            # Extract and log summary
            search_result = data.get("data", {}).get("searchResult", {})
            total_results = search_result.get("totalCount") or search_result.get("totalResults") or 0
            if total_results > 0:
                logger.info(f"Found {total_results} total results")
            else:
                logger.info("Received response (total count not available)")

            return data

        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON response: {str(e)}")
            raise ScraperException(f"Invalid JSON response: {str(e)}") from e
        except Exception as e:
            logger.error(f"Unexpected error during search: {str(e)}")
            raise ScraperException(f"Search failed: {str(e)}") from e

    def _extract_nested_value(self, data: Any, path: str, default: Any = None) -> Any:
        """
        Safely extract nested value using dot notation path.

        Args:
            data: Data structure to extract from
            path: Dot-separated path (e.g., "priceInfo.currentPrice.price")
            default: Default value if path doesn't exist

        Returns:
            Extracted value or default
        """
        try:
            keys = path.split(".")
            value = data
            for key in keys:
                if isinstance(value, dict):
                    value = value.get(key)
                elif isinstance(value, list) and key.isdigit():
                    value = value[int(key)] if int(key) < len(value) else None
                else:
                    return default
                if value is None:
                    return default
            return value
        except (KeyError, AttributeError, TypeError, IndexError, ValueError):
            return default

    def _flatten_dict(self, d: Dict[str, Any], parent_key: str = "", sep: str = "_") -> Dict[str, Any]:
        """
        Flatten nested dictionary.

        Args:
            d: Dictionary to flatten
            parent_key: Parent key prefix
            sep: Separator for keys

        Returns:
            Flattened dictionary
        """
        items = []
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(self._flatten_dict(v, new_key, sep=sep).items())
            elif isinstance(v, list) and len(v) > 0 and isinstance(v[0], dict):
                # Handle list of dicts by creating indexed entries
                for i, item in enumerate(v):
                    if isinstance(item, dict):
                        items.extend(self._flatten_dict(item, f"{new_key}_{i}", sep=sep).items())
                    else:
                        items.append((f"{new_key}_{i}", item))
            else:
                items.append((new_key, v))
        return dict(items)

    def _extract_all_fields(self, item: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract all possible fields from a product item.

        Args:
            item: Raw product item from API

        Returns:
            Dictionary with all extracted fields
        """
        product = {}

        # Helper function to safely get nested values
        def safe_get(data: Any, *keys: str, default: Any = None) -> Any:
            """Safely get nested dictionary value."""
            try:
                result = data
                for key in keys:
                    if isinstance(result, dict):
                        result = result.get(key)
                    elif isinstance(result, list) and isinstance(key, int) and 0 <= key < len(result):
                        result = result[key]
                    else:
                        return default
                    if result is None:
                        return default
                return result
            except (KeyError, AttributeError, TypeError, IndexError):
                return default

        # Core identifiers
        product["usItemId"] = safe_get(item, "usItemId") or safe_get(item, "id") or safe_get(item, "itemId")
        product["itemId"] = safe_get(item, "itemId") or safe_get(item, "id") or product.get("usItemId")
        product["productId"] = safe_get(item, "productId") or safe_get(item, "product_id") or product.get("usItemId")
        product["sku"] = safe_get(item, "sku") or safe_get(item, "SKU")
        product["upc"] = safe_get(item, "upc") or safe_get(item, "UPC")
        product["gtin"] = safe_get(item, "gtin") or safe_get(item, "GTIN")
        product["modelNumber"] = safe_get(item, "modelNumber") or safe_get(item, "model_number") or safe_get(item, "model")
        product["partNumber"] = safe_get(item, "partNumber") or safe_get(item, "part_number") or safe_get(item, "part")

        # Basic information
        product["name"] = safe_get(item, "name") or safe_get(item, "title") or safe_get(item, "productName")
        product["productName"] = product.get("name")
        product["displayName"] = safe_get(item, "displayName") or safe_get(item, "display_name") or product.get("name")
        product["shortDescription"] = safe_get(item, "shortDescription") or safe_get(item, "short_description") or safe_get(item, "description")
        product["longDescription"] = safe_get(item, "longDescription") or safe_get(item, "long_description") or safe_get(item, "fullDescription")
        product["description"] = safe_get(item, "description") or safe_get(item, "shortDescription")

        # Brand and manufacturer
        product["brand"] = safe_get(item, "brand") or safe_get(item, "brandName") or safe_get(item, "brand_name")
        product["brandName"] = product.get("brand")
        product["manufacturer"] = safe_get(item, "manufacturer") or safe_get(item, "manufacturerName") or safe_get(item, "manufacturer_name")
        product["manufacturerName"] = product.get("manufacturer")
        product["manufacturerNumber"] = safe_get(item, "manufacturerNumber") or safe_get(item, "manufacturer_number") or safe_get(item, "mfrNumber")

        # Price information - comprehensive extraction
        price_info = safe_get(item, "priceInfo") or {}
        current_price = safe_get(price_info, "currentPrice") or safe_get(item, "currentPrice") or {}
        list_price_obj = safe_get(price_info, "listPrice") or safe_get(item, "listPrice") or {}

        product["price"] = (
            safe_get(current_price, "price") or
            safe_get(current_price, "amount") or
            safe_get(price_info, "price") or
            safe_get(item, "price")
        )
        product["currency"] = (
            safe_get(current_price, "currencyUnit") or
            safe_get(current_price, "currencyCode") or
            safe_get(current_price, "currency") or
            safe_get(price_info, "currencyUnit") or
            safe_get(item, "currency") or
            "USD"
        )
        product["currencyUnit"] = product.get("currency")
        product["currencyCode"] = product.get("currency")
        product["displayPrice"] = (
            safe_get(current_price, "displayPrice") or
            safe_get(current_price, "displayAmount") or
            safe_get(price_info, "displayPrice") or
            safe_get(item, "displayPrice")
        )
        product["listPrice"] = (
            safe_get(list_price_obj, "price") or
            safe_get(list_price_obj, "amount") or
            safe_get(price_info, "listPrice") or
            safe_get(item, "listPrice")
        )
        product["listDisplayPrice"] = (
            safe_get(list_price_obj, "displayPrice") or
            safe_get(list_price_obj, "displayAmount") or
            safe_get(item, "listDisplayPrice")
        )
        product["wasPrice"] = (
            safe_get(current_price, "wasPrice") or
            safe_get(current_price, "was_price") or
            safe_get(price_info, "wasPrice") or
            safe_get(item, "wasPrice")
        )
        product["wasDisplayPrice"] = (
            safe_get(current_price, "wasDisplayPrice") or
            safe_get(price_info, "wasDisplayPrice") or
            safe_get(item, "wasDisplayPrice")
        )
        product["savingsAmount"] = (
            safe_get(current_price, "savingsAmount") or
            safe_get(price_info, "savingsAmount") or
            safe_get(item, "savingsAmount")
        )
        product["savingsDisplayAmount"] = (
            safe_get(current_price, "savingsDisplayAmount") or
            safe_get(price_info, "savingsDisplayAmount") or
            safe_get(item, "savingsDisplayAmount")
        )
        product["savingsPercent"] = (
            safe_get(current_price, "savingsPercent") or
            safe_get(price_info, "savingsPercent") or
            safe_get(item, "savingsPercent")
        )
        product["unitPrice"] = safe_get(current_price, "unitPrice") or safe_get(price_info, "unitPrice")
        product["unitDisplayPrice"] = safe_get(current_price, "unitDisplayPrice") or safe_get(price_info, "unitDisplayPrice")
        product["unitOfMeasure"] = safe_get(current_price, "unitOfMeasure") or safe_get(price_info, "unitOfMeasure")
        product["priceType"] = safe_get(current_price, "priceType") or safe_get(price_info, "priceType")
        product["rollback"] = safe_get(current_price, "rollback") or safe_get(price_info, "rollback") or safe_get(item, "rollback")
        product["clearance"] = safe_get(current_price, "clearance") or safe_get(price_info, "clearance") or safe_get(item, "clearance")
        product["specialBuy"] = safe_get(current_price, "specialBuy") or safe_get(price_info, "specialBuy") or safe_get(item, "specialBuy")
        product["reducedPrice"] = safe_get(current_price, "reducedPrice") or safe_get(price_info, "reducedPrice")
        product["limitedTimeOffer"] = safe_get(current_price, "limitedTimeOffer") or safe_get(price_info, "limitedTimeOffer")
        product["priceInfo"] = price_info  # Store full price info

        # Rating and reviews
        rating = safe_get(item, "rating") or {}
        product["averageRating"] = (
            safe_get(rating, "averageRating") or
            safe_get(rating, "rating") or
            safe_get(item, "averageRating") or
            safe_get(item, "rating")
        )
        product["rating"] = product.get("averageRating")
        product["numberOfReviews"] = (
            safe_get(rating, "numberOfReviews") or
            safe_get(rating, "reviewCount") or
            safe_get(rating, "reviews") or
            safe_get(item, "numberOfReviews") or
            safe_get(item, "reviewCount")
        )
        product["reviewCount"] = product.get("numberOfReviews")
        product["ratingValue"] = safe_get(rating, "ratingValue") or product.get("averageRating")
        product["ratingCount"] = safe_get(rating, "ratingCount") or product.get("numberOfReviews")
        product["starRating"] = safe_get(rating, "starRating") or product.get("averageRating")
        product["ratingDistribution"] = safe_get(rating, "ratingDistribution") or safe_get(rating, "distribution")
        product["rating"] = rating  # Store full rating object

        # Images - comprehensive extraction
        image = safe_get(item, "image") or {}
        images = safe_get(item, "images") or safe_get(item, "imageInfo") or []
        if images and isinstance(images, list) and len(images) > 0:
            primary_image = images[0] if isinstance(images[0], dict) else {"url": images[0]}
        else:
            primary_image = image

        product["imageUrl"] = (
            safe_get(image, "url") or
            safe_get(primary_image, "url") or
            safe_get(item, "imageUrl") or
            safe_get(item, "image_url")
        )
        product["thumbnailUrl"] = (
            safe_get(image, "thumbnailUrl") or
            safe_get(primary_image, "thumbnailUrl") or
            safe_get(image, "smallUrl") or
            safe_get(item, "thumbnailUrl") or
            product.get("imageUrl")
        )
        product["largeImageUrl"] = (
            safe_get(image, "largeUrl") or
            safe_get(primary_image, "largeUrl") or
            safe_get(image, "url") or
            product.get("imageUrl")
        )
        product["primaryImage"] = primary_image
        product["images"] = images if isinstance(images, list) else ([image] if image else [])
        product["imageInfo"] = images if isinstance(images, list) else []

        # URLs
        product["canonicalUrl"] = safe_get(item, "canonicalUrl") or safe_get(item, "canonical_url") or safe_get(item, "url")
        product["productUrl"] = product.get("canonicalUrl")
        product["url"] = product.get("canonicalUrl")
        product["shareUrl"] = safe_get(item, "shareUrl") or safe_get(item, "share_url") or product.get("url")
        product["mobileUrl"] = safe_get(item, "mobileUrl") or safe_get(item, "mobile_url") or product.get("url")

        # Seller information
        seller = safe_get(item, "seller") or {}
        product["sellerName"] = (
            safe_get(seller, "name") or
            safe_get(seller, "displayName") or
            safe_get(item, "sellerName") or
            safe_get(item, "seller_name")
        )
        product["sellerId"] = safe_get(seller, "id") or safe_get(seller, "sellerId") or safe_get(item, "sellerId")
        product["isMarketplace"] = safe_get(seller, "isMarketplace") or safe_get(item, "isMarketplace") or safe_get(item, "marketplace")
        product["isWalmart"] = safe_get(seller, "isWalmart") or safe_get(item, "isWalmart") or (not product.get("isMarketplace"))
        product["seller"] = seller  # Store full seller object

        # Availability
        availability = safe_get(item, "availability") or {}
        product["availabilityStatus"] = (
            safe_get(availability, "status") or
            safe_get(availability, "availabilityStatus") or
            safe_get(item, "availabilityStatus") or
            safe_get(item, "availability_status")
        )
        availability_status = product.get("availabilityStatus") or ""
        availability_status_lower = availability_status.lower() if isinstance(availability_status, str) else ""
        product["inStock"] = (
            safe_get(availability, "inStock") or
            safe_get(availability, "in_stock") or
            safe_get(item, "inStock") or
            safe_get(item, "in_stock") or
            (availability_status_lower in ["in_stock", "available", "in stock"])
        )
        product["stockLevel"] = safe_get(availability, "stockLevel") or safe_get(item, "stockLevel")
        product["availableQuantity"] = safe_get(availability, "availableQuantity") or safe_get(item, "availableQuantity")
        product["lowStock"] = safe_get(availability, "lowStock") or safe_get(item, "lowStock")
        product["outOfStock"] = safe_get(availability, "outOfStock") or safe_get(item, "outOfStock") or (not product.get("inStock"))
        product["backorderable"] = safe_get(availability, "backorderable") or safe_get(item, "backorderable")
        product["preorderable"] = safe_get(availability, "preorderable") or safe_get(item, "preorderable")
        product["availability"] = availability  # Store full availability object

        # Fulfillment
        fulfillment = safe_get(item, "fulfillment") or safe_get(item, "fulfillmentSummary") or {}
        product["fulfillmentType"] = (
            safe_get(fulfillment, "fulfillmentType") or
            safe_get(fulfillment, "type") or
            safe_get(item, "fulfillmentType")
        )
        product["shippingAvailable"] = (
            safe_get(fulfillment, "shippingAvailable") or
            safe_get(fulfillment, "shipping_available") or
            safe_get(item, "shippingAvailable")
        )
        product["pickupAvailable"] = (
            safe_get(fulfillment, "pickupAvailable") or
            safe_get(fulfillment, "pickup_available") or
            safe_get(item, "pickupAvailable")
        )
        product["deliveryAvailable"] = (
            safe_get(fulfillment, "deliveryAvailable") or
            safe_get(fulfillment, "delivery_available") or
            safe_get(item, "deliveryAvailable")
        )
        product["freeShipping"] = (
            safe_get(fulfillment, "freeShipping") or
            safe_get(fulfillment, "free_shipping") or
            safe_get(item, "freeShipping")
        )
        product["freePickup"] = safe_get(fulfillment, "freePickup") or safe_get(item, "freePickup")
        product["estimatedDeliveryDays"] = (
            safe_get(fulfillment, "estimatedDeliveryDays") or
            safe_get(fulfillment, "estimated_delivery_days") or
            safe_get(item, "estimatedDeliveryDays")
        )
        product["estimatedShipDate"] = safe_get(fulfillment, "estimatedShipDate") or safe_get(item, "estimatedShipDate")
        product["readyToShipNow"] = safe_get(fulfillment, "readyToShipNow") or safe_get(item, "readyToShipNow")
        product["twoDayShippingAvailable"] = (
            safe_get(fulfillment, "twoDayShippingAvailable") or
            safe_get(fulfillment, "two_day_shipping") or
            safe_get(item, "twoDayShippingAvailable")
        )
        product["sameDayDeliveryAvailable"] = (
            safe_get(fulfillment, "sameDayDeliveryAvailable") or
            safe_get(item, "sameDayDeliveryAvailable")
        )
        product["storePickupAvailable"] = (
            safe_get(fulfillment, "storePickupAvailable") or
            safe_get(item, "storePickupAvailable")
        )
        product["fulfillmentSummary"] = fulfillment  # Store full fulfillment object

        # Variants
        variants = safe_get(item, "variants") or safe_get(item, "variantCriteria") or []
        product["variantCriteria"] = variants
        product["variants"] = variants
        product["hasVariants"] = bool(variants and len(variants) > 0)
        product["variantCount"] = len(variants) if isinstance(variants, list) else 0

        # Badges and promotions
        badges = safe_get(item, "badges") or safe_get(item, "badge") or []
        if not isinstance(badges, list):
            badges = [badges] if badges else []
        product["badges"] = badges
        product["offers"] = safe_get(item, "offers") or safe_get(item, "promotions") or []
        product["promotions"] = safe_get(item, "promotions") or []

        # Categories
        category = safe_get(item, "category") or {}
        product["categoryId"] = (
            safe_get(category, "id") or
            safe_get(category, "categoryId") or
            safe_get(item, "categoryId") or
            safe_get(item, "catId")
        )
        product["categoryName"] = (
            safe_get(category, "name") or
            safe_get(category, "categoryName") or
            safe_get(item, "categoryName")
        )
        product["categoryPath"] = (
            safe_get(category, "path") or
            safe_get(category, "categoryPath") or
            safe_get(item, "categoryPath") or
            []
        )
        product["department"] = safe_get(category, "department") or safe_get(item, "department")
        product["departmentId"] = safe_get(category, "departmentId") or safe_get(item, "departmentId")
        product["category"] = category  # Store full category object

        # Specifications and attributes
        product["specifications"] = safe_get(item, "specifications") or safe_get(item, "specs") or []
        product["attributes"] = safe_get(item, "attributes") or safe_get(item, "properties") or {}
        product["features"] = safe_get(item, "features") or safe_get(item, "keyFeatures") or []
        product["keyFeatures"] = product.get("features")

        # Dimensions and weight
        dimensions = safe_get(item, "dimensions") or {}
        product["length"] = safe_get(dimensions, "length") or safe_get(item, "length")
        product["width"] = safe_get(dimensions, "width") or safe_get(item, "width")
        product["height"] = safe_get(dimensions, "height") or safe_get(item, "height")
        product["weight"] = safe_get(dimensions, "weight") or safe_get(item, "weight") or safe_get(item, "weightValue")
        product["dimensions"] = dimensions  # Store full dimensions object

        # Bundle information
        bundle_info = safe_get(item, "bundleInfo") or {}
        product["isBundle"] = safe_get(bundle_info, "isBundle") or safe_get(item, "isBundle") or safe_get(item, "bundle")
        product["bundleInfo"] = bundle_info

        # Related products
        product["relatedItemIds"] = safe_get(item, "relatedItemIds") or safe_get(item, "relatedItems") or []
        product["frequentlyBoughtTogether"] = safe_get(item, "frequentlyBoughtTogether") or safe_get(item, "fbt") or []
        product["similarItems"] = safe_get(item, "similarItems") or safe_get(item, "similar") or []
        product["sponsoredItems"] = safe_get(item, "sponsoredItems") or safe_get(item, "sponsored") or []

        # Additional flags
        product["isNew"] = safe_get(item, "isNew") or safe_get(item, "new") or safe_get(item, "is_new")
        product["isBestSeller"] = safe_get(item, "isBestSeller") or safe_get(item, "bestSeller") or safe_get(item, "best_seller")
        product["isFeatured"] = safe_get(item, "isFeatured") or safe_get(item, "featured") or safe_get(item, "is_featured")
        product["isSponsored"] = safe_get(item, "isSponsored") or safe_get(item, "sponsored") or safe_get(item, "is_sponsored")
        product["isTwoDayShipping"] = safe_get(item, "isTwoDayShipping") or safe_get(item, "twoDayShipping")
        product["isPickupToday"] = safe_get(item, "isPickupToday") or safe_get(item, "pickupToday")
        product["isOnlineOnly"] = safe_get(item, "isOnlineOnly") or safe_get(item, "onlineOnly")
        product["isStoreOnly"] = safe_get(item, "isStoreOnly") or safe_get(item, "storeOnly")

        # Timestamps
        product["releaseDate"] = safe_get(item, "releaseDate") or safe_get(item, "release_date")
        product["lastUpdated"] = safe_get(item, "lastUpdated") or safe_get(item, "last_updated") or safe_get(item, "updatedAt")
        product["createdAt"] = safe_get(item, "createdAt") or safe_get(item, "created_at")

        # Store all remaining fields that weren't explicitly extracted
        additional_fields = {}
        extracted_keys = set([
            "usItemId", "itemId", "productId", "sku", "upc", "gtin", "modelNumber", "partNumber",
            "name", "productName", "displayName", "shortDescription", "longDescription", "description",
            "brand", "brandName", "manufacturer", "manufacturerName", "manufacturerNumber",
            "priceInfo", "currentPrice", "listPrice", "price", "currency", "currencyUnit", "currencyCode",
            "displayPrice", "listDisplayPrice", "wasPrice", "wasDisplayPrice", "savingsAmount",
            "savingsDisplayAmount", "savingsPercent", "unitPrice", "unitDisplayPrice", "unitOfMeasure",
            "priceType", "rollback", "clearance", "specialBuy", "reducedPrice", "limitedTimeOffer",
            "rating", "averageRating", "numberOfReviews", "reviewCount", "ratingValue", "ratingCount",
            "starRating", "ratingDistribution",
            "image", "imageInfo", "primaryImage", "images", "imageUrl", "thumbnailUrl", "largeImageUrl",
            "canonicalUrl", "productUrl", "url", "shareUrl", "mobileUrl",
            "seller", "sellerName", "sellerId", "isMarketplace", "isWalmart",
            "availability", "availabilityStatus", "inStock", "stockLevel", "availableQuantity",
            "lowStock", "outOfStock", "backorderable", "preorderable",
            "fulfillmentSummary", "fulfillmentType", "shippingAvailable", "pickupAvailable",
            "deliveryAvailable", "freeShipping", "freePickup", "estimatedDeliveryDays",
            "estimatedShipDate", "readyToShipNow", "twoDayShippingAvailable", "sameDayDeliveryAvailable",
            "storePickupAvailable",
            "variantCriteria", "variants", "hasVariants", "variantCount",
            "badges", "offers", "promotions",
            "category", "categoryId", "categoryName", "categoryPath", "department", "departmentId",
            "specifications", "attributes", "features", "keyFeatures",
            "dimensions", "length", "width", "height", "weight",
            "bundleInfo", "isBundle",
            "relatedItemIds", "frequentlyBoughtTogether", "similarItems", "sponsoredItems",
            "isNew", "isBestSeller", "isFeatured", "isSponsored", "isTwoDayShipping",
            "isPickupToday", "isOnlineOnly", "isStoreOnly",
            "releaseDate", "lastUpdated", "createdAt",
            "id", "title", "type", "status"
        ])

        # Collect any fields not already extracted
        for key, value in item.items():
            if key not in extracted_keys and value is not None:
                additional_fields[key] = value

        if additional_fields:
            product["additionalData"] = additional_fields

        # Remove None values for cleaner output (optional - comment out if you want to keep None values)
        product = {k: v for k, v in product.items() if v is not None or k in ["additionalData", "priceInfo", "rating", "seller", "availability", "fulfillmentSummary", "category", "dimensions", "bundleInfo"]}

        return product

    def extract_products(self, response_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Extract all possible product information from API response.

        Args:
            response_data: Raw API response data

        Returns:
            List of extracted product dictionaries with all available fields
        """
        products = []
        try:
            # Try different possible response structures
            data = response_data.get("data", {})
            
            # Path 1: data.search.searchResult.itemStacks (actual working structure)
            search = data.get("search", {})
            search_result = search.get("searchResult", {}) if isinstance(search, dict) else {}
            
            # Also try direct searchResult for backwards compatibility
            if not search_result:
                search_result = data.get("searchResult", {}) if isinstance(data, dict) else {}
            
            items = []
            
            # Path 1: itemStacks -> itemsV2/items (primary path based on actual response)
            if "itemStacks" in search_result and search_result["itemStacks"]:
                for stack in search_result["itemStacks"]:
                    if isinstance(stack, dict):
                        # Try itemsV2 first (current structure), then items (fallback)
                        stack_items = stack.get("itemsV2") or stack.get("items", [])
                        if isinstance(stack_items, list):
                            items.extend(stack_items)
            
            # Path 2: Direct items in searchResult
            if not items and "items" in search_result:
                items = search_result["items"] if isinstance(search_result["items"], list) else []
            
            # Path 3: Products in searchResult
            if not items and "products" in search_result:
                items = search_result["products"] if isinstance(search_result["products"], list) else []
            
            # Path 4: itemStacks at root level in data
            if not items and "itemStacks" in data:
                for stack in data["itemStacks"] if isinstance(data["itemStacks"], list) else []:
                    if isinstance(stack, dict) and "items" in stack:
                        items.extend(stack["items"] if isinstance(stack["items"], list) else [])
            
            # Path 5: Items at root level in data
            if not items and "items" in data:
                items = data["items"] if isinstance(data["items"], list) else []
            
            # Path 6: Products at root level
            if not items and "products" in data:
                items = data["products"] if isinstance(data["products"], list) else []
            
            # Path 7: Direct items at root level
            if not items and "items" in response_data:
                items = response_data["items"] if isinstance(response_data["items"], list) else []
            
            # Path 8: Check if the entire response is a list
            if not items and isinstance(response_data, list):
                items = response_data

            logger.debug(f"Found {len(items)} items in response")

            # Extract all fields from each item
            for idx, item in enumerate(items):
                if not isinstance(item, dict):
                    logger.warning(f"Skipping non-dict item at index {idx}")
                    continue
                
                try:
                    product = self._extract_all_fields(item)
                    products.append(product)
                except Exception as e:
                    import traceback
                    logger.warning(f"Error extracting product at index {idx}: {type(e).__name__}: {str(e)}")
                    logger.debug(f"Traceback: {traceback.format_exc()}")
                    # Try to extract at least basic fields even if full extraction fails
                    try:
                        basic_product = {
                            "usItemId": item.get("usItemId") or item.get("id"),
                            "name": item.get("name") or item.get("title"),
                            "raw_data": item  # Include raw data as fallback - contains all fields
                        }
                        products.append(basic_product)
                    except:
                        pass

            logger.info(f"Extracted {len(products)} products with all available fields")
            return products

        except Exception as e:
            logger.error(f"Error extracting products: {str(e)}", exc_info=True)
            # Return empty list or try to salvage partial data
            return []

    def save_results(
        self, data: Dict[str, Any], search_params: SearchQueryParams, products: List[Dict[str, Any]]
    ):
        """
        Save results to files.

        Args:
            data: Raw response data
            search_params: Search parameters used
            products: Extracted products list
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        query_safe = search_params.query.replace(" ", "_").lower()
        base_filename = f"walmart_{query_safe}_page{search_params.page}_{timestamp}"

        if self.config.save_json:
            json_path = self.config.output_dir / f"{base_filename}.json"
            output_data = {
                "metadata": {
                    "query": search_params.query,
                    "page": search_params.page,
                    "timestamp": timestamp,
                    "total_products": len(products),
                },
                "raw_response": data,
                "products": products,
            }

            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(output_data, f, indent=2, ensure_ascii=False)

            logger.info(f"Saved JSON to: {json_path}")

        if self.config.save_csv and products:
            try:
                import pandas as pd

                csv_path = self.config.output_dir / f"{base_filename}.csv"
                
                # Flatten nested structures for CSV export
                flattened_products = []
                for product in products:
                    flattened = self._flatten_dict(product.copy(), sep="_")
                    # Convert lists and dicts to JSON strings for CSV
                    for key, value in flattened.items():
                        if isinstance(value, (dict, list)):
                            try:
                                flattened[key] = json.dumps(value, ensure_ascii=False)
                            except (TypeError, ValueError):
                                flattened[key] = str(value)
                    flattened_products.append(flattened)
                
                df = pd.DataFrame(flattened_products)
                df.to_csv(csv_path, index=False, encoding="utf-8")
                logger.info(f"Saved CSV to: {csv_path} ({len(df.columns)} columns)")
            except ImportError:
                logger.warning("pandas not installed, skipping CSV export. Install with: pip install pandas")
            except Exception as e:
                logger.error(f"Failed to save CSV: {str(e)}")
                logger.debug(f"CSV export error details: {str(e)}", exc_info=True)

    def scrape(
        self, query: str, page: int = 1, save_results: bool = True, **kwargs
    ) -> Dict[str, Any]:
        """
        Main scraping method - convenience wrapper.

        Args:
            query: Search query string
            page: Page number (default: 1)
            save_results: Whether to save results to files
            **kwargs: Additional search parameters

        Returns:
            Dictionary containing search results and metadata
        """
        # Build search parameters
        search_params = SearchQueryParams(query=query, page=page, **kwargs)

        # Perform search
        response_data = self.search(search_params)

        # Extract products
        products = self.extract_products(response_data)

        # Save results if requested
        if save_results:
            self.save_results(response_data, search_params, products)

        return {
            "search_params": search_params.model_dump(),
            "products": products,
            "raw_response": response_data,
            "total_products": len(products),
        }


# ============================================================================
# CLI Entry Point
# ============================================================================


def main():
    """Main entry point for CLI usage."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Walmart Product Scraper - Professional scraping tool"
    )
    parser.add_argument("query", help="Search query")
    parser.add_argument("-p", "--page", type=int, default=1, help="Page number (default: 1)")
    parser.add_argument("--output-dir", type=Path, default=Path("output"), help="Output directory")
    parser.add_argument("--save-json", action="store_true", default=True, help="Save as JSON")
    parser.add_argument("--save-csv", action="store_true", help="Save as CSV")
    parser.add_argument("--no-save", action="store_true", help="Don't save results")
    parser.add_argument("--timeout", type=int, default=30, help="Request timeout (seconds)")

    args = parser.parse_args()

    # Create configuration
    config = ScraperConfig(
        output_dir=args.output_dir,
        save_json=args.save_json and not args.no_save,
        save_csv=args.save_csv and not args.no_save,
        timeout=args.timeout,
    )

    # Initialize scraper
    scraper = WalmartProductScraper(config=config)

    try:
        # Perform scrape
        results = scraper.scrape(query=args.query, page=args.page, save_results=not args.no_save)

        # Print summary
        print("\n" + "=" * 60)
        print("SCRAPING RESULTS")
        print("=" * 60)
        print(f"Query: {args.query}")
        print(f"Page: {args.page}")
        print(f"Products found: {results['total_products']}")
        print("=" * 60)

        if not args.no_save:
            print(f"\nResults saved to: {config.output_dir.absolute()}")

    except Exception as e:
        logger.error(f"Scraping failed: {str(e)}")
        raise


if __name__ == "__main__":
    # Example usage
    if len(__import__("sys").argv) == 1:
        # Interactive/demo mode
        logger.info("Running in demo mode")
        scraper = WalmartProductScraper()

        # Example search
        results = scraper.scrape(
            query="wireless headphones",
            page=1,
            save_results=True,
        )

        print(f"\n✅ Scraped {results['total_products']} products")
    else:
        # CLI mode
        main()
r(func):
            return func
        return decorator

    def stop_after_attempt(*args):
        return lambda x: x

    def wait_exponential(*args, **kwargs):
        return lambda x: x

    def retry_if_exception_type(*args):
        return lambda x: True


# ============================================================================
# Pydantic Models for Type Safety
# ============================================================================


class ProductPriceInfo(BaseModel):
    """Price information model."""

    price: Optional[float] = None
    currencyUnit: Optional[str] = None
    currencyCode: Optional[str] = None
    amount: Optional[float] = None
    displayAmount: Optional[str] = None
    displayPrice: Optional[str] = None


class ProductCurrentPrice(BaseModel):
    """Current price details."""

    price: Optional[float] = None
    currencyUnit: Optional[str] = None
    currencyCode: Optional[str] = None
    amount: Optional[float] = None
    displayAmount: Optional[str] = None
    displayPrice: Optional[str] = None
    wasPrice: Optional[float] = None
    wasDisplayPrice: Optional[str] = None
    listPrice: Optional[float] = None
    listDisplayPrice: Optional[str] = None
    savingsAmount: Optional[float] = None
    savingsDisplayAmount: Optional[str] = None
    savingsPercent: Optional[float] = None
    unitPrice: Optional[float] = None
    unitDisplayPrice: Optional[str] = None
    unitOfMeasure: Optional[str] = None
    priceType: Optional[str] = None
    rollback: Optional[bool] = None
    clearance: Optional[bool] = None
    specialBuy: Optional[bool] = None
    reducedPrice: Optional[bool] = None
    limitedTimeOffer: Optional[bool] = None


class ProductListPrice(BaseModel):
    """List price details."""

    price: Optional[float] = None
    currencyUnit: Optional[str] = None
    currencyCode: Optional[str] = None
    amount: Optional[float] = None
    displayAmount: Optional[str] = None
    displayPrice: Optional[str] = None


class ProductPriceComparison(BaseModel):
    """Price comparison information."""

    basePrice: Optional[float] = None
    competitorPrice: Optional[float] = None
    competitorDisplayPrice: Optional[str] = None
    matchType: Optional[str] = None


class ProductImageInfo(BaseModel):
    """Image information model."""

    url: Optional[str] = None
    thumbnailUrl: Optional[str] = None
    largeUrl: Optional[str] = None
    mediumUrl: Optional[str] = None
    smallUrl: Optional[str] = None
    altText: Optional[str] = None
    height: Optional[int] = None
    width: Optional[int] = None
    imageId: Optional[str] = None
    primary: Optional[bool] = None


class ProductRating(BaseModel):
    """Product rating information."""

    averageRating: Optional[float] = None
    numberOfReviews: Optional[int] = None
    ratingValue: Optional[float] = None
    ratingCount: Optional[int] = None
    reviewCount: Optional[int] = None
    starRating: Optional[float] = None
    ratingDistribution: Optional[Dict[str, int]] = None


class ProductSeller(BaseModel):
    """Seller information."""

    name: Optional[str] = None
    id: Optional[str] = None
    sellerId: Optional[str] = None
    displayName: Optional[str] = None
    isMarketplace: Optional[bool] = None
    isWalmart: Optional[bool] = None
    fulfillmentType: Optional[str] = None


class ProductBadge(BaseModel):
    """Product badge/promotion information."""

    badgeType: Optional[str] = None
    badgeText: Optional[str] = None
    badgeColor: Optional[str] = None
    iconUrl: Optional[str] = None
    priority: Optional[int] = None


class ProductFulfillmentSummary(BaseModel):
    """Fulfillment summary information."""

    fulfillmentType: Optional[str] = None
    fulfillmentOption: Optional[str] = None
    shippingAvailable: Optional[bool] = None
    pickupAvailable: Optional[bool] = None
    deliveryAvailable: Optional[bool] = None
    twoDayShippingAvailable: Optional[bool] = None
    sameDayDeliveryAvailable: Optional[bool] = None
    storePickupAvailable: Optional[bool] = None
    freeShipping: Optional[bool] = None
    freePickup: Optional[bool] = None
    estimatedDeliveryDays: Optional[int] = None
    estimatedShipDate: Optional[str] = None
    readyToShipNow: Optional[bool] = None


class ProductVariantCriteria(BaseModel):
    """Product variant criteria (size, color, etc.)."""

    name: Optional[str] = None
    value: Optional[str] = None
    displayValue: Optional[str] = None
    type: Optional[str] = None


class ProductSpecification(BaseModel):
    """Product specification/attribute."""

    name: Optional[str] = None
    value: Optional[Any] = None
    displayName: Optional[str] = None
    displayValue: Optional[str] = None


class ProductDimension(BaseModel):
    """Product dimension information."""

    length: Optional[float] = None
    width: Optional[float] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    unit: Optional[str] = None
    dimensionUnit: Optional[str] = None
    weightUnit: Optional[str] = None


class ProductOffer(BaseModel):
    """Product offer/promotion information."""

    offerType: Optional[str] = None
    offerText: Optional[str] = None
    offerValue: Optional[float] = None
    validFrom: Optional[str] = None
    validTo: Optional[str] = None
    terms: Optional[str] = None


class ProductCategory(BaseModel):
    """Product category information."""

    id: Optional[str] = None
    name: Optional[str] = None
    path: Optional[str] = None
    categoryPath: Optional[List[str]] = None
    department: Optional[str] = None
    departmentId: Optional[str] = None


class ProductReviewSummary(BaseModel):
    """Product review summary."""

    totalReviews: Optional[int] = None
    averageRating: Optional[float] = None
    ratingBreakdown: Optional[Dict[str, int]] = None
    verifiedPurchaseCount: Optional[int] = None
    recommendationRate: Optional[float] = None


class ProductAvailability(BaseModel):
    """Product availability information."""

    status: Optional[str] = None
    availabilityStatus: Optional[str] = None
    inStock: Optional[bool] = None
    stockLevel: Optional[str] = None
    availableQuantity: Optional[int] = None
    lowStock: Optional[bool] = None
    outOfStock: Optional[bool] = None
    backorderable: Optional[bool] = None
    preorderable: Optional[bool] = None


class ProductBundleInfo(BaseModel):
    """Product bundle information."""

    isBundle: Optional[bool] = None
    bundleItems: Optional[List[Dict[str, Any]]] = None
    bundlePrice: Optional[float] = None
    bundleSavings: Optional[float] = None


class ProductRelatedInfo(BaseModel):
    """Related product information."""

    relatedItemIds: Optional[List[str]] = None
    frequentlyBoughtTogether: Optional[List[str]] = None
    similarItems: Optional[List[str]] = None
    sponsoredItems: Optional[List[str]] = None


class Product(BaseModel):
    """Comprehensive product model with all possible fields."""

    # Core identifiers
    usItemId: Optional[str] = None
    itemId: Optional[str] = None
    productId: Optional[str] = None
    sku: Optional[str] = None
    upc: Optional[str] = None
    gtin: Optional[str] = None
    modelNumber: Optional[str] = None
    partNumber: Optional[str] = None

    # Basic information
    name: Optional[str] = None
    productName: Optional[str] = None
    displayName: Optional[str] = None
    shortDescription: Optional[str] = None
    longDescription: Optional[str] = None
    description: Optional[str] = None

    # Brand and manufacturer
    brand: Optional[str] = None
    brandName: Optional[str] = None
    manufacturer: Optional[str] = None
    manufacturerName: Optional[str] = None
    manufacturerNumber: Optional[str] = None

    # Pricing information (nested)
    priceInfo: Optional[Dict[str, Any]] = None
    currentPrice: Optional[ProductCurrentPrice] = None
    listPrice: Optional[ProductListPrice] = None
    price: Optional[float] = None
    currency: Optional[str] = None
    currencyUnit: Optional[str] = None
    currencyCode: Optional[str] = None
    displayPrice: Optional[str] = None
    wasPrice: Optional[float] = None
    wasDisplayPrice: Optional[str] = None
    savingsAmount: Optional[float] = None
    savingsDisplayAmount: Optional[str] = None
    savingsPercent: Optional[float] = None
    unitPrice: Optional[float] = None
    unitDisplayPrice: Optional[str] = None
    priceComparison: Optional[ProductPriceComparison] = None
    priceType: Optional[str] = None
    rollback: Optional[bool] = None
    clearance: Optional[bool] = None
    specialBuy: Optional[bool] = None
    reducedPrice: Optional[bool] = None
    limitedTimeOffer: Optional[bool] = None

    # Rating and reviews
    rating: Optional[ProductRating] = None
    averageRating: Optional[float] = None
    numberOfReviews: Optional[int] = None
    reviewCount: Optional[int] = None
    ratingValue: Optional[float] = None
    ratingCount: Optional[int] = None
    reviewSummary: Optional[ProductReviewSummary] = None

    # Images
    image: Optional[ProductImageInfo] = None
    imageInfo: Optional[List[ProductImageInfo]] = None
    primaryImage: Optional[ProductImageInfo] = None
    thumbnailImage: Optional[ProductImageInfo] = None
    images: Optional[List[str]] = None
    imageUrl: Optional[str] = None
    thumbnailUrl: Optional[str] = None
    largeImageUrl: Optional[str] = None

    # URLs
    canonicalUrl: Optional[str] = None
    productUrl: Optional[str] = None
    url: Optional[str] = None
    shareUrl: Optional[str] = None
    mobileUrl: Optional[str] = None

    # Seller information
    seller: Optional[ProductSeller] = None
    sellerName: Optional[str] = None
    sellerId: Optional[str] = None
    isMarketplace: Optional[bool] = None
    isWalmart: Optional[bool] = None

    # Availability
    availability: Optional[ProductAvailability] = None
    availabilityStatus: Optional[str] = None
    inStock: Optional[bool] = None
    stockLevel: Optional[str] = None
    availableQuantity: Optional[int] = None

    # Fulfillment
    fulfillmentSummary: Optional[ProductFulfillmentSummary] = None
    fulfillmentType: Optional[str] = None
    shippingAvailable: Optional[bool] = None
    pickupAvailable: Optional[bool] = None
    deliveryAvailable: Optional[bool] = None
    freeShipping: Optional[bool] = None
    estimatedDeliveryDays: Optional[int] = None

    # Variants
    variantCriteria: Optional[List[ProductVariantCriteria]] = None
    variants: Optional[List[Dict[str, Any]]] = None
    hasVariants: Optional[bool] = None
    variantCount: Optional[int] = None

    # Badges and promotions
    badges: Optional[List[ProductBadge]] = None
    badge: Optional[ProductBadge] = None
    offers: Optional[List[ProductOffer]] = None
    promotions: Optional[List[str]] = None

    # Categories
    category: Optional[ProductCategory] = None
    categoryId: Optional[str] = None
    categoryName: Optional[str] = None
    categoryPath: Optional[List[str]] = None
    department: Optional[str] = None
    departmentId: Optional[str] = None

    # Specifications and attributes
    specifications: Optional[List[ProductSpecification]] = None
    attributes: Optional[Dict[str, Any]] = None
    features: Optional[List[str]] = None
    keyFeatures: Optional[List[str]] = None

    # Dimensions and weight
    dimensions: Optional[ProductDimension] = None
    length: Optional[float] = None
    width: Optional[float] = None
    height: Optional[float] = None
    weight: Optional[float] = None

    # Bundle information
    bundleInfo: Optional[ProductBundleInfo] = None
    isBundle: Optional[bool] = None

    # Related products
    relatedInfo: Optional[ProductRelatedInfo] = None

    # Additional metadata
    isNew: Optional[bool] = None
    isBestSeller: Optional[bool] = None
    isFeatured: Optional[bool] = None
    isSponsored: Optional[bool] = None
    isTwoDayShipping: Optional[bool] = None
    isPickupToday: Optional[bool] = None
    isOnlineOnly: Optional[bool] = None
    isStoreOnly: Optional[bool] = None

    # Timestamps
    releaseDate: Optional[str] = None
    lastUpdated: Optional[str] = None
    createdAt: Optional[str] = None

    # Additional fields (catch-all for any other fields)
    additionalData: Optional[Dict[str, Any]] = None

    class Config:
        extra = "allow"  # Allow extra fields not defined in the model


class SearchQueryParams(BaseModel):
    """Search query parameters model with validation."""

    query: str = Field(..., description="Search query string")
    page: int = Field(default=1, ge=1, description="Page number (1-indexed)")
    sort: str = Field(default="best_match", description="Sort order")
    page_size: int = Field(default=40, ge=1, le=40, alias="ps")
    cat_id: str = Field(default="", description="Category ID filter")
    facet: str = Field(default="", description="Facet filter")
    min_price: Optional[str] = Field(default=None, description="Minimum price")
    max_price: Optional[str] = Field(default=None, description="Maximum price")

    @field_validator("query")
    @classmethod
    def validate_query(cls, v: str) -> str:
        """Validate and sanitize search query."""
        if not v or not v.strip():
            raise ValueError("Search query cannot be empty")
        return v.strip()

    class Config:
        populate_by_name = True


class ScraperConfig(BaseModel):
    """Configuration model for the scraper."""

    base_url: str = Field(
        default="https://www.walmart.com/orchestra/snb/graphql/Search/194101a266fb3ec558070023b0eeb304f624c645345ca16966a27551f3aae693/search",
        description="Walmart GraphQL endpoint URL",
    )
    timeout: int = Field(default=30, ge=1, description="Request timeout in seconds")
    max_retries: int = Field(default=3, ge=1, le=10, description="Maximum retry attempts")
    retry_backoff: float = Field(
        default=1.5, ge=1.0, description="Exponential backoff multiplier"
    )
    user_agent: str = Field(
        default="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
        description="User agent string",
    )
    output_dir: Path = Field(
        default_factory=lambda: Path("output"), description="Output directory for results"
    )
    save_json: bool = Field(default=True, description="Save results as JSON")
    save_csv: bool = Field(default=False, description="Save results as CSV")


# ============================================================================
# Custom Exceptions
# ============================================================================


class ScraperException(Exception):
    """Base exception for scraper errors."""

    pass


class APIError(ScraperException):
    """Raised when API returns an error response."""

    def __init__(self, status_code: int, message: str, errors: Optional[List] = None):
        self.status_code = status_code
        self.message = message
        self.errors = errors or []
        super().__init__(f"API Error {status_code}: {message}")


class RateLimitError(ScraperException):
    """Raised when rate limit is exceeded."""

    pass


# ============================================================================
# Walmart Scraper Class
# ============================================================================


class WalmartProductScraper:
    """
    Professional Walmart product scraper with advanced features.

    Features:
    - Automatic retry with exponential backoff
    - Anti-bot protection with curl_cffi
    - Type-safe configuration and parameters
    - Comprehensive error handling
    - Structured logging
    - Multiple output formats
    """

    def __init__(
        self,
        config: Optional[ScraperConfig] = None,
        cookies: Optional[Dict[str, str]] = None,
        headers: Optional[Dict[str, str]] = None,
    ):
        """
        Initialize the scraper.

        Args:
            config: Scraper configuration (uses defaults if not provided)
            cookies: HTTP cookies dictionary
            headers: HTTP headers dictionary
        """
        self.config = config or ScraperConfig()
        self.cookies = cookies or self._default_cookies()
        self.headers = headers or self._default_headers()

        # Ensure output directory exists
        self.config.output_dir.mkdir(parents=True, exist_ok=True)

        logger.info(f"Walmart Product Scraper initialized")
        logger.info(f"Output directory: {self.config.output_dir.absolute()}")

    @staticmethod
    def _default_cookies() -> Dict[str, str]:
        """Get default cookies."""
        return {
            "_pxvid": "26c575c2-ed41-11f0-959b-b65c97ed0ecf",
            "adblocked": "false",
            "ACID": "a318bc3c-31ad-48ff-a101-cba67bf10fc5",
            "_m": "9",
            "hasACID": "true",
            "abqme": "true",
            "vtc": "S-puFtuCr3rcpLg2Vxyti4",
            "_pxhd": "1e62cd98676bbe13554c8f7362d086f265753ab1744b3fcd0489d53e9d4cec6e:26c575c2-ed41-11f0-959b-b65c97ed0ecf",
            "io_id": "63eb1763-d1af-4e00-a4f6-1b4ddabe321a",
            "isoLoc": "IN_TN_t3",
            "pxcts": "bd3a5ed4-edef-11f0-bc08-0eecd02a0c7b",
            "_intlbu": "false",
            "_shcc": "US",
            "assortmentStoreId": "3081",
            "hasLocData": "1",
            "xpth": "x-o-mart%2BB2C~x-o-mverified%2Bfalse",
            "xpa": "E1bBU|Nhde5|O8qqV|TCS94|fdm-7|jM1ax|lHJlk|lT3eI",
            "exp-ck": "E1bBU1Nhde51O8qqV1TCS941fdm-71lT3eI1",
            "bstc": "QezrhzehCEeXBu2EO13QQM",
            "xpm": "1%2B1768027439%2BS-puFtuCr3rcpLg2Vxyti4~%2B0",
            "userAppVersion": "usweb-1.235.0-5ca673ec46a30eba5092bca21cfbc320fd9e191a-O71857r",
            "_astc": "e2f9c12c2f34ea597e2e2e07ebc6b000",
            "dimensionData": "927",
            "AID": "wmlspartner=0:reflectorid=0000000000000000000000:lastupd=1768027587003",
        }

    def _default_headers(self) -> Dict[str, str]:
        """Get default headers matching working get_response.py."""
        return {
            "accept": "application/json",
            "accept-language": "en-US",
            "content-type": "application/json",
            "dnt": "1",
            "downlink": "10",
            "dpr": "1",
            "priority": "u=1, i",
            "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Linux"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "tenant-id": "elh9ie",
            "user-agent": self.config.user_agent,
            "wm_mp": "true",
            "x-apollo-operation-name": "Search",
            "x-enable-server-timing": "1",
            "x-latency-trace": "1",
            "x-o-bu": "WALMART-US",
            "x-o-ccm": "server",
            "x-o-gql-query": "query Search",
            "x-o-mart": "B2C",
            "x-o-platform": "rweb",
            "x-o-platform-version": "usweb-1.235.0-5ca673ec46a30eba5092bca21cfbc320fd9e191a-O71857r",
            "x-o-segment": "oaoh",
        }

    def _build_request_params(self, search_params: SearchQueryParams) -> Dict[str, str]:
        """Build GraphQL request parameters matching Walmart's API structure."""
        
        # Build the complete variables dict matching the working get_response.py structure
        # All fields must be INSIDE the variables JSON string
        variables = {
            "id": "",
            "affinityOverride": "default",
            "dealsId": "",
            "query": search_params.query,
            "nudgeContext": "",
            "page": search_params.page,
            "prg": "desktop",
            "catId": search_params.cat_id or "",
            "facet": search_params.facet or "",
            "sort": search_params.sort,
            "rawFacet": "",
            "seoPath": "",
            "ps": search_params.page_size,
            "limit": search_params.page_size,
            "ptss": "",
            "trsp": "",
            "beShelfId": "",
            "recall_set": "",
            "module_search": "",
            "min_price": search_params.min_price or "",
            "max_price": search_params.max_price or "",
            "storeSlotBooked": "",
            "additionalQueryParams": {
                "hidden_facet": None,
                "translation": None,
                "isMoreOptionsTileEnabled": True,
                "isGenAiEnabled": True,
                "rootDimension": "",
                "altQuery": "",
                "selectedFilter": "",
                "neuralSearchSeeAll": False,
                "isModuleArrayReq": False,
                "isLMPBrowsePage": False,
            },
            "searchArgs": {
                "query": search_params.query,
                "cat_id": search_params.cat_id or "",
                "prg": "desktop",
                "facet": search_params.facet or "",
            },
            "ffAwareSearchOptOut": False,
            "enableDesktopHighlights": False,
            "enableVolumePricing": False,
            "enableCopyBlock": True,
            "enableVariantCount": False,
            "enableSlaBadgeV2": False,
            "fitmentFieldParams": {
                "powerSportEnabled": True,
                "dynamicFitmentEnabled": True,
                "extendedAttributesEnabled": True,
                "fuelTypeEnabled": True,
            },
            "fitmentSearchParams": {
                "id": "",
                "affinityOverride": "default",
                "dealsId": "",
                "query": search_params.query,
                "nudgeContext": "",
                "page": search_params.page,
                "prg": "desktop",
                "catId": search_params.cat_id or "",
                "facet": search_params.facet or "",
                "sort": search_params.sort,
                "rawFacet": "",
                "seoPath": "",
                "ps": search_params.page_size,
                "limit": search_params.page_size,
                "ptss": "",
                "trsp": "",
                "beShelfId": "",
                "recall_set": "",
                "module_search": "",
                "min_price": search_params.min_price or "",
                "max_price": search_params.max_price or "",
                "storeSlotBooked": "",
                "additionalQueryParams": {
                    "hidden_facet": None,
                    "translation": None,
                    "isMoreOptionsTileEnabled": True,
                    "isGenAiEnabled": True,
                    "rootDimension": "",
                    "altQuery": "",
                    "selectedFilter": "",
                    "neuralSearchSeeAll": False,
                    "isModuleArrayReq": False,
                    "isLMPBrowsePage": False,
                },
                "searchArgs": {
                    "query": search_params.query,
                    "cat_id": search_params.cat_id or "",
                    "prg": "desktop",
                    "facet": search_params.facet or "",
                },
                "ffAwareSearchOptOut": False,
                "enableDesktopHighlights": False,
                "enableVolumePricing": False,
                "enableCopyBlock": True,
                "enableVariantCount": False,
                "enableSlaBadgeV2": False,
                "cat_id": "",
                "_be_shelf_id": "",
            },
            "searchParams": {
                "id": "",
                "affinityOverride": "default",
                "dealsId": "",
                "query": search_params.query,
                "nudgeContext": "",
                "page": search_params.page,
                "prg": "desktop",
                "catId": search_params.cat_id or "",
                "facet": search_params.facet or "",
                "sort": search_params.sort,
                "rawFacet": "",
                "seoPath": "",
                "ps": search_params.page_size,
                "limit": search_params.page_size,
                "ptss": "",
                "trsp": "",
                "beShelfId": "",
                "recall_set": "",
                "module_search": "",
                "min_price": search_params.min_price or "",
                "max_price": search_params.max_price or "",
                "storeSlotBooked": "",
                "additionalQueryParams": {
                    "hidden_facet": None,
                    "translation": None,
                    "isMoreOptionsTileEnabled": True,
                    "isGenAiEnabled": True,
                    "rootDimension": "",
                    "altQuery": "",
                    "selectedFilter": "",
                    "neuralSearchSeeAll": False,
                    "isModuleArrayReq": False,
                    "isLMPBrowsePage": False,
                },
                "searchArgs": {
                    "query": search_params.query,
                    "cat_id": search_params.cat_id or "",
                    "prg": "desktop",
                    "facet": search_params.facet or "",
                },
                "ffAwareSearchOptOut": False,
                "enableDesktopHighlights": False,
                "enableVolumePricing": False,
                "enableCopyBlock": True,
                "enableVariantCount": False,
                "enableSlaBadgeV2": False,
                "cat_id": "",
                "_be_shelf_id": "",
            },
            "enableFashionTopNav": False,
            "enableUnifiedSchema": False,
            "version": "v1",
            "enableRelatedSearches": True,
            "enablePortableFacets": True,
            "enableFacetCount": True,
            "fetchMarquee": True,
            "fetchSkyline": True,
            "fetchGallery": False,
            "fetchSbaTop": True,
            "fetchSBAV1": True,
            "fungibilityEnabled": False,
            "enableAdsPromoData": False,
            "fetchDac": True,
            "tenant": "WM_GLASS",
            "enableMultiSave": False,
            "enableInStoreShelfMessage": False,
            "enableSellerType": False,
            "enableItemRank": False,
            "enableOptimisticWeightUpdate": False,
            "enableAdditionalSearchDepartmentAnalytics": True,
            "enableFulfillmentTagsEnhacements": False,
            "enableRxDrugScheduleModal": False,
            "enablePromoData": True,
            "enableSignInToSeePrice": False,
            "enablePromotionMessages": False,
            "enableItemLimits": False,
            "enableCanAddToList": False,
            "enableIsFreeWarranty": False,
            "enableShopSimilarBottomSheet": False,
            "adsParams": {
                "fungibilityEnabled": False,
            },
            "pageType": "SearchPage",
        }

        # Build params with variables as JSON string (matching working get_response.py)
        params_dict = {
            "variables": json.dumps(variables, separators=(',', ':')),  # Compact JSON
        }
        
        return params_dict

    def _update_headers_for_query(self, search_params: SearchQueryParams) -> Dict[str, str]:
        """Update headers with query-specific values matching working get_response.py."""
        query_encoded = quote(search_params.query)
        referer_url = f"https://www.walmart.com/search?q={query_encoded}&page={search_params.page}&affinityOverride=default"

        headers = self.headers.copy()
        headers["referer"] = referer_url
        headers["wm_page_url"] = referer_url
        headers["wm_qos.correlation_id"] = f"UXu-njYCPXNmhC8j8wY_lb1XJdcfuy2kRaJk"  # Use consistent correlation ID
        
        # Add optional headers if needed (from working get_response.py)
        # baggage, traceparent, x-o-correlation-id, wm-client-traceid can be added if needed

        return headers

    def _make_request(
        self, params: Dict[str, str], headers: Dict[str, str]
    ) -> requests.Response:
        """
        Make HTTP request with retry logic.

        Args:
            params: Request parameters
            headers: Request headers

        Returns:
            Response object

        Raises:
            APIError: If API returns an error
            RateLimitError: If rate limited
        """
        import time

        max_attempts = self.config.max_retries
        for attempt in range(1, max_attempts + 1):
            try:
                logger.debug(f"Making request to {self.config.base_url} (attempt {attempt}/{max_attempts})")

                # Build request kwargs (matching working get_response.py)
                request_kwargs = {
                    "url": self.config.base_url,
                    "params": params,
                    "headers": headers,
                    "cookies": self.cookies,
                    "timeout": self.config.timeout,
                }

                # Only use impersonate if curl_cffi is available (optional for anti-bot)
                if HAS_CURL_CFFI:
                    request_kwargs["impersonate"] = "chrome110"

                # Use standard requests (as in working get_response.py)
                # curl_cffi is optional for additional anti-bot protection
                response = curl_requests.get(**request_kwargs)

                # Check for rate limiting (429)
                if response.status_code == 429:
                    if attempt < max_attempts:
                        wait_time = self.config.retry_backoff ** attempt
                        logger.warning(f"Rate limited (429), waiting {wait_time:.1f}s before retry...")
                        time.sleep(wait_time)
                        continue
                    raise RateLimitError("Rate limit exceeded after retries")

                # Check for API-level errors in response BEFORE raising for status
                try:
                    data = response.json()
                    if "errors" in data:
                        error_messages = [e.get("message", "Unknown error") for e in data["errors"]]
                        logger.error(f"API errors: {error_messages}")

                        # Check for rate limit in error messages
                        if any(
                            "403" in str(e) or "rate limit" in str(e).lower() or "429" in str(e)
                            for e in error_messages
                        ):
                            if attempt < max_attempts:
                                wait_time = self.config.retry_backoff ** attempt
                                logger.warning(f"Rate limit detected in errors, waiting {wait_time:.1f}s before retry...")
                                time.sleep(wait_time)
                                continue
                            raise RateLimitError("Rate limit exceeded after retries")

                        # For non-rate-limit errors, raise immediately with detailed message
                        error_text = "; ".join(error_messages)
                        logger.error(f"API Error {response.status_code}: {error_text}")
                        raise APIError(
                            status_code=response.status_code,
                            message=error_text,
                            errors=data["errors"],
                        )
                except (json.JSONDecodeError, ValueError):
                    # Response is not JSON or parsing failed
                    # Try to get text response for debugging
                    try:
                        error_text = response.text[:500]  # First 500 chars
                        logger.debug(f"Non-JSON response: {error_text}")
                    except:
                        pass

                # Check for other HTTP errors AFTER checking for API-level errors
                if response.status_code >= 400:
                    error_text = f"HTTP {response.status_code}"
                    try:
                        # Try to get response text for better error message
                        text = response.text[:500]
                        if text:
                            error_text += f": {text}"
                    except:
                        pass
                    if attempt < max_attempts and response.status_code >= 500:
                        # Retry on server errors (5xx)
                        wait_time = self.config.retry_backoff ** attempt
                        logger.warning(f"Server error ({response.status_code}), waiting {wait_time:.1f}s before retry...")
                        time.sleep(wait_time)
                        continue
                    # For client errors (4xx), don't retry but provide better error message
                    response.raise_for_status()

                logger.info(f"Request successful: {response.status_code}")
                return response

            except (RateLimitError, APIError):
                # Re-raise rate limit and API errors (they handle their own retries)
                raise
            except Exception as e:
                if attempt < max_attempts:
                    wait_time = self.config.retry_backoff ** attempt
                    logger.warning(f"Request failed (attempt {attempt}/{max_attempts}): {str(e)}")
                    logger.info(f"Retrying in {wait_time:.1f}s...")
                    time.sleep(wait_time)
                    continue
                logger.error(f"Request failed after {max_attempts} attempts: {str(e)}")
                raise ScraperException(f"Request failed after {max_attempts} attempts: {str(e)}") from e

    def search(self, search_params: SearchQueryParams) -> Dict[str, Any]:
        """
        Search for products on Walmart.

        Args:
            search_params: Search parameters

        Returns:
            Parsed response data

        Raises:
            APIError: If API request fails
            ScraperException: For other scraper errors
        """
        logger.info(f"Searching for: '{search_params.query}' (page {search_params.page})")

        # Build request parameters
        params = self._build_request_params(search_params)
        headers = self._update_headers_for_query(search_params)

        # Make request
        try:
            response = self._make_request(params, headers)
            data = response.json()

            # Extract and log summary
            search_result = data.get("data", {}).get("searchResult", {})
            total_results = search_result.get("totalCount") or search_result.get("totalResults") or 0
            if total_results > 0:
                logger.info(f"Found {total_results} total results")
            else:
                logger.info("Received response (total count not available)")

            return data

        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON response: {str(e)}")
            raise ScraperException(f"Invalid JSON response: {str(e)}") from e
        except Exception as e:
            logger.error(f"Unexpected error during search: {str(e)}")
            raise ScraperException(f"Search failed: {str(e)}") from e

    def _extract_nested_value(self, data: Any, path: str, default: Any = None) -> Any:
        """
        Safely extract nested value using dot notation path.

        Args:
            data: Data structure to extract from
            path: Dot-separated path (e.g., "priceInfo.currentPrice.price")
            default: Default value if path doesn't exist

        Returns:
            Extracted value or default
        """
        try:
            keys = path.split(".")
            value = data
            for key in keys:
                if isinstance(value, dict):
                    value = value.get(key)
                elif isinstance(value, list) and key.isdigit():
                    value = value[int(key)] if int(key) < len(value) else None
                else:
                    return default
                if value is None:
                    return default
            return value
        except (KeyError, AttributeError, TypeError, IndexError, ValueError):
            return default

    def _flatten_dict(self, d: Dict[str, Any], parent_key: str = "", sep: str = "_") -> Dict[str, Any]:
        """
        Flatten nested dictionary.

        Args:
            d: Dictionary to flatten
            parent_key: Parent key prefix
            sep: Separator for keys

        Returns:
            Flattened dictionary
        """
        items = []
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(self._flatten_dict(v, new_key, sep=sep).items())
            elif isinstance(v, list) and len(v) > 0 and isinstance(v[0], dict):
                # Handle list of dicts by creating indexed entries
                for i, item in enumerate(v):
                    if isinstance(item, dict):
                        items.extend(self._flatten_dict(item, f"{new_key}_{i}", sep=sep).items())
                    else:
                        items.append((f"{new_key}_{i}", item))
            else:
                items.append((new_key, v))
        return dict(items)

    def _extract_all_fields(self, item: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract all possible fields from a product item.

        Args:
            item: Raw product item from API

        Returns:
            Dictionary with all extracted fields
        """
        product = {}

        # Helper function to safely get nested values
        def safe_get(data: Any, *keys: str, default: Any = None) -> Any:
            """Safely get nested dictionary value."""
            try:
                result = data
                for key in keys:
                    if isinstance(result, dict):
                        result = result.get(key)
                    elif isinstance(result, list) and isinstance(key, int) and 0 <= key < len(result):
                        result = result[key]
                    else:
                        return default
                    if result is None:
                        return default
                return result
            except (KeyError, AttributeError, TypeError, IndexError):
                return default

        # Core identifiers
        product["usItemId"] = safe_get(item, "usItemId") or safe_get(item, "id") or safe_get(item, "itemId")
        product["itemId"] = safe_get(item, "itemId") or safe_get(item, "id") or product.get("usItemId")
        product["productId"] = safe_get(item, "productId") or safe_get(item, "product_id") or product.get("usItemId")
        product["sku"] = safe_get(item, "sku") or safe_get(item, "SKU")
        product["upc"] = safe_get(item, "upc") or safe_get(item, "UPC")
        product["gtin"] = safe_get(item, "gtin") or safe_get(item, "GTIN")
        product["modelNumber"] = safe_get(item, "modelNumber") or safe_get(item, "model_number") or safe_get(item, "model")
        product["partNumber"] = safe_get(item, "partNumber") or safe_get(item, "part_number") or safe_get(item, "part")

        # Basic information
        product["name"] = safe_get(item, "name") or safe_get(item, "title") or safe_get(item, "productName")
        product["productName"] = product.get("name")
        product["displayName"] = safe_get(item, "displayName") or safe_get(item, "display_name") or product.get("name")
        product["shortDescription"] = safe_get(item, "shortDescription") or safe_get(item, "short_description") or safe_get(item, "description")
        product["longDescription"] = safe_get(item, "longDescription") or safe_get(item, "long_description") or safe_get(item, "fullDescription")
        product["description"] = safe_get(item, "description") or safe_get(item, "shortDescription")

        # Brand and manufacturer
        product["brand"] = safe_get(item, "brand") or safe_get(item, "brandName") or safe_get(item, "brand_name")
        product["brandName"] = product.get("brand")
        product["manufacturer"] = safe_get(item, "manufacturer") or safe_get(item, "manufacturerName") or safe_get(item, "manufacturer_name")
        product["manufacturerName"] = product.get("manufacturer")
        product["manufacturerNumber"] = safe_get(item, "manufacturerNumber") or safe_get(item, "manufacturer_number") or safe_get(item, "mfrNumber")

        # Price information - comprehensive extraction
        price_info = safe_get(item, "priceInfo") or {}
        current_price = safe_get(price_info, "currentPrice") or safe_get(item, "currentPrice") or {}
        list_price_obj = safe_get(price_info, "listPrice") or safe_get(item, "listPrice") or {}

        product["price"] = (
            safe_get(current_price, "price") or
            safe_get(current_price, "amount") or
            safe_get(price_info, "price") or
            safe_get(item, "price")
        )
        product["currency"] = (
            safe_get(current_price, "currencyUnit") or
            safe_get(current_price, "currencyCode") or
            safe_get(current_price, "currency") or
            safe_get(price_info, "currencyUnit") or
            safe_get(item, "currency") or
            "USD"
        )
        product["currencyUnit"] = product.get("currency")
        product["currencyCode"] = product.get("currency")
        product["displayPrice"] = (
            safe_get(current_price, "displayPrice") or
            safe_get(current_price, "displayAmount") or
            safe_get(price_info, "displayPrice") or
            safe_get(item, "displayPrice")
        )
        product["listPrice"] = (
            safe_get(list_price_obj, "price") or
            safe_get(list_price_obj, "amount") or
            safe_get(price_info, "listPrice") or
            safe_get(item, "listPrice")
        )
        product["listDisplayPrice"] = (
            safe_get(list_price_obj, "displayPrice") or
            safe_get(list_price_obj, "displayAmount") or
            safe_get(item, "listDisplayPrice")
        )
        product["wasPrice"] = (
            safe_get(current_price, "wasPrice") or
            safe_get(current_price, "was_price") or
            safe_get(price_info, "wasPrice") or
            safe_get(item, "wasPrice")
        )
        product["wasDisplayPrice"] = (
            safe_get(current_price, "wasDisplayPrice") or
            safe_get(price_info, "wasDisplayPrice") or
            safe_get(item, "wasDisplayPrice")
        )
        product["savingsAmount"] = (
            safe_get(current_price, "savingsAmount") or
            safe_get(price_info, "savingsAmount") or
            safe_get(item, "savingsAmount")
        )
        product["savingsDisplayAmount"] = (
            safe_get(current_price, "savingsDisplayAmount") or
            safe_get(price_info, "savingsDisplayAmount") or
            safe_get(item, "savingsDisplayAmount")
        )
        product["savingsPercent"] = (
            safe_get(current_price, "savingsPercent") or
            safe_get(price_info, "savingsPercent") or
            safe_get(item, "savingsPercent")
        )
        product["unitPrice"] = safe_get(current_price, "unitPrice") or safe_get(price_info, "unitPrice")
        product["unitDisplayPrice"] = safe_get(current_price, "unitDisplayPrice") or safe_get(price_info, "unitDisplayPrice")
        product["unitOfMeasure"] = safe_get(current_price, "unitOfMeasure") or safe_get(price_info, "unitOfMeasure")
        product["priceType"] = safe_get(current_price, "priceType") or safe_get(price_info, "priceType")
        product["rollback"] = safe_get(current_price, "rollback") or safe_get(price_info, "rollback") or safe_get(item, "rollback")
        product["clearance"] = safe_get(current_price, "clearance") or safe_get(price_info, "clearance") or safe_get(item, "clearance")
        product["specialBuy"] = safe_get(current_price, "specialBuy") or safe_get(price_info, "specialBuy") or safe_get(item, "specialBuy")
        product["reducedPrice"] = safe_get(current_price, "reducedPrice") or safe_get(price_info, "reducedPrice")
        product["limitedTimeOffer"] = safe_get(current_price, "limitedTimeOffer") or safe_get(price_info, "limitedTimeOffer")
        product["priceInfo"] = price_info  # Store full price info

        # Rating and reviews
        rating = safe_get(item, "rating") or {}
        product["averageRating"] = (
            safe_get(rating, "averageRating") or
            safe_get(rating, "rating") or
            safe_get(item, "averageRating") or
            safe_get(item, "rating")
        )
        product["rating"] = product.get("averageRating")
        product["numberOfReviews"] = (
            safe_get(rating, "numberOfReviews") or
            safe_get(rating, "reviewCount") or
            safe_get(rating, "reviews") or
            safe_get(item, "numberOfReviews") or
            safe_get(item, "reviewCount")
        )
        product["reviewCount"] = product.get("numberOfReviews")
        product["ratingValue"] = safe_get(rating, "ratingValue") or product.get("averageRating")
        product["ratingCount"] = safe_get(rating, "ratingCount") or product.get("numberOfReviews")
        product["starRating"] = safe_get(rating, "starRating") or product.get("averageRating")
        product["ratingDistribution"] = safe_get(rating, "ratingDistribution") or safe_get(rating, "distribution")
        product["rating"] = rating  # Store full rating object

        # Images - comprehensive extraction
        image = safe_get(item, "image") or {}
        images = safe_get(item, "images") or safe_get(item, "imageInfo") or []
        if images and isinstance(images, list) and len(images) > 0:
            primary_image = images[0] if isinstance(images[0], dict) else {"url": images[0]}
        else:
            primary_image = image

        product["imageUrl"] = (
            safe_get(image, "url") or
            safe_get(primary_image, "url") or
            safe_get(item, "imageUrl") or
            safe_get(item, "image_url")
        )
        product["thumbnailUrl"] = (
            safe_get(image, "thumbnailUrl") or
            safe_get(primary_image, "thumbnailUrl") or
            safe_get(image, "smallUrl") or
            safe_get(item, "thumbnailUrl") or
            product.get("imageUrl")
        )
        product["largeImageUrl"] = (
            safe_get(image, "largeUrl") or
            safe_get(primary_image, "largeUrl") or
            safe_get(image, "url") or
            product.get("imageUrl")
        )
        product["primaryImage"] = primary_image
        product["images"] = images if isinstance(images, list) else ([image] if image else [])
        product["imageInfo"] = images if isinstance(images, list) else []

        # URLs
        product["canonicalUrl"] = safe_get(item, "canonicalUrl") or safe_get(item, "canonical_url") or safe_get(item, "url")
        product["productUrl"] = product.get("canonicalUrl")
        product["url"] = product.get("canonicalUrl")
        product["shareUrl"] = safe_get(item, "shareUrl") or safe_get(item, "share_url") or product.get("url")
        product["mobileUrl"] = safe_get(item, "mobileUrl") or safe_get(item, "mobile_url") or product.get("url")

        # Seller information
        seller = safe_get(item, "seller") or {}
        product["sellerName"] = (
            safe_get(seller, "name") or
            safe_get(seller, "displayName") or
            safe_get(item, "sellerName") or
            safe_get(item, "seller_name")
        )
        product["sellerId"] = safe_get(seller, "id") or safe_get(seller, "sellerId") or safe_get(item, "sellerId")
        product["isMarketplace"] = safe_get(seller, "isMarketplace") or safe_get(item, "isMarketplace") or safe_get(item, "marketplace")
        product["isWalmart"] = safe_get(seller, "isWalmart") or safe_get(item, "isWalmart") or (not product.get("isMarketplace"))
        product["seller"] = seller  # Store full seller object

        # Availability
        availability = safe_get(item, "availability") or {}
        product["availabilityStatus"] = (
            safe_get(availability, "status") or
            safe_get(availability, "availabilityStatus") or
            safe_get(item, "availabilityStatus") or
            safe_get(item, "availability_status")
        )
        availability_status = product.get("availabilityStatus") or ""
        availability_status_lower = availability_status.lower() if isinstance(availability_status, str) else ""
        product["inStock"] = (
            safe_get(availability, "inStock") or
            safe_get(availability, "in_stock") or
            safe_get(item, "inStock") or
            safe_get(item, "in_stock") or
            (availability_status_lower in ["in_stock", "available", "in stock"])
        )
        product["stockLevel"] = safe_get(availability, "stockLevel") or safe_get(item, "stockLevel")
        product["availableQuantity"] = safe_get(availability, "availableQuantity") or safe_get(item, "availableQuantity")
        product["lowStock"] = safe_get(availability, "lowStock") or safe_get(item, "lowStock")
        product["outOfStock"] = safe_get(availability, "outOfStock") or safe_get(item, "outOfStock") or (not product.get("inStock"))
        product["backorderable"] = safe_get(availability, "backorderable") or safe_get(item, "backorderable")
        product["preorderable"] = safe_get(availability, "preorderable") or safe_get(item, "preorderable")
        product["availability"] = availability  # Store full availability object

        # Fulfillment
        fulfillment = safe_get(item, "fulfillment") or safe_get(item, "fulfillmentSummary") or {}
        product["fulfillmentType"] = (
            safe_get(fulfillment, "fulfillmentType") or
            safe_get(fulfillment, "type") or
            safe_get(item, "fulfillmentType")
        )
        product["shippingAvailable"] = (
            safe_get(fulfillment, "shippingAvailable") or
            safe_get(fulfillment, "shipping_available") or
            safe_get(item, "shippingAvailable")
        )
        product["pickupAvailable"] = (
            safe_get(fulfillment, "pickupAvailable") or
            safe_get(fulfillment, "pickup_available") or
            safe_get(item, "pickupAvailable")
        )
        product["deliveryAvailable"] = (
            safe_get(fulfillment, "deliveryAvailable") or
            safe_get(fulfillment, "delivery_available") or
            safe_get(item, "deliveryAvailable")
        )
        product["freeShipping"] = (
            safe_get(fulfillment, "freeShipping") or
            safe_get(fulfillment, "free_shipping") or
            safe_get(item, "freeShipping")
        )
        product["freePickup"] = safe_get(fulfillment, "freePickup") or safe_get(item, "freePickup")
        product["estimatedDeliveryDays"] = (
            safe_get(fulfillment, "estimatedDeliveryDays") or
            safe_get(fulfillment, "estimated_delivery_days") or
            safe_get(item, "estimatedDeliveryDays")
        )
        product["estimatedShipDate"] = safe_get(fulfillment, "estimatedShipDate") or safe_get(item, "estimatedShipDate")
        product["readyToShipNow"] = safe_get(fulfillment, "readyToShipNow") or safe_get(item, "readyToShipNow")
        product["twoDayShippingAvailable"] = (
            safe_get(fulfillment, "twoDayShippingAvailable") or
            safe_get(fulfillment, "two_day_shipping") or
            safe_get(item, "twoDayShippingAvailable")
        )
        product["sameDayDeliveryAvailable"] = (
            safe_get(fulfillment, "sameDayDeliveryAvailable") or
            safe_get(item, "sameDayDeliveryAvailable")
        )
        product["storePickupAvailable"] = (
            safe_get(fulfillment, "storePickupAvailable") or
            safe_get(item, "storePickupAvailable")
        )
        product["fulfillmentSummary"] = fulfillment  # Store full fulfillment object

        # Variants
        variants = safe_get(item, "variants") or safe_get(item, "variantCriteria") or []
        product["variantCriteria"] = variants
        product["variants"] = variants
        product["hasVariants"] = bool(variants and len(variants) > 0)
        product["variantCount"] = len(variants) if isinstance(variants, list) else 0

        # Badges and promotions
        badges = safe_get(item, "badges") or safe_get(item, "badge") or []
        if not isinstance(badges, list):
            badges = [badges] if badges else []
        product["badges"] = badges
        product["offers"] = safe_get(item, "offers") or safe_get(item, "promotions") or []
        product["promotions"] = safe_get(item, "promotions") or []

        # Categories
        category = safe_get(item, "category") or {}
        product["categoryId"] = (
            safe_get(category, "id") or
            safe_get(category, "categoryId") or
            safe_get(item, "categoryId") or
            safe_get(item, "catId")
        )
        product["categoryName"] = (
            safe_get(category, "name") or
            safe_get(category, "categoryName") or
            safe_get(item, "categoryName")
        )
        product["categoryPath"] = (
            safe_get(category, "path") or
            safe_get(category, "categoryPath") or
            safe_get(item, "categoryPath") or
            []
        )
        product["department"] = safe_get(category, "department") or safe_get(item, "department")
        product["departmentId"] = safe_get(category, "departmentId") or safe_get(item, "departmentId")
        product["category"] = category  # Store full category object

        # Specifications and attributes
        product["specifications"] = safe_get(item, "specifications") or safe_get(item, "specs") or []
        product["attributes"] = safe_get(item, "attributes") or safe_get(item, "properties") or {}
        product["features"] = safe_get(item, "features") or safe_get(item, "keyFeatures") or []
        product["keyFeatures"] = product.get("features")

        # Dimensions and weight
        dimensions = safe_get(item, "dimensions") or {}
        product["length"] = safe_get(dimensions, "length") or safe_get(item, "length")
        product["width"] = safe_get(dimensions, "width") or safe_get(item, "width")
        product["height"] = safe_get(dimensions, "height") or safe_get(item, "height")
        product["weight"] = safe_get(dimensions, "weight") or safe_get(item, "weight") or safe_get(item, "weightValue")
        product["dimensions"] = dimensions  # Store full dimensions object

        # Bundle information
        bundle_info = safe_get(item, "bundleInfo") or {}
        product["isBundle"] = safe_get(bundle_info, "isBundle") or safe_get(item, "isBundle") or safe_get(item, "bundle")
        product["bundleInfo"] = bundle_info

        # Related products
        product["relatedItemIds"] = safe_get(item, "relatedItemIds") or safe_get(item, "relatedItems") or []
        product["frequentlyBoughtTogether"] = safe_get(item, "frequentlyBoughtTogether") or safe_get(item, "fbt") or []
        product["similarItems"] = safe_get(item, "similarItems") or safe_get(item, "similar") or []
        product["sponsoredItems"] = safe_get(item, "sponsoredItems") or safe_get(item, "sponsored") or []

        # Additional flags
        product["isNew"] = safe_get(item, "isNew") or safe_get(item, "new") or safe_get(item, "is_new")
        product["isBestSeller"] = safe_get(item, "isBestSeller") or safe_get(item, "bestSeller") or safe_get(item, "best_seller")
        product["isFeatured"] = safe_get(item, "isFeatured") or safe_get(item, "featured") or safe_get(item, "is_featured")
        product["isSponsored"] = safe_get(item, "isSponsored") or safe_get(item, "sponsored") or safe_get(item, "is_sponsored")
        product["isTwoDayShipping"] = safe_get(item, "isTwoDayShipping") or safe_get(item, "twoDayShipping")
        product["isPickupToday"] = safe_get(item, "isPickupToday") or safe_get(item, "pickupToday")
        product["isOnlineOnly"] = safe_get(item, "isOnlineOnly") or safe_get(item, "onlineOnly")
        product["isStoreOnly"] = safe_get(item, "isStoreOnly") or safe_get(item, "storeOnly")

        # Timestamps
        product["releaseDate"] = safe_get(item, "releaseDate") or safe_get(item, "release_date")
        product["lastUpdated"] = safe_get(item, "lastUpdated") or safe_get(item, "last_updated") or safe_get(item, "updatedAt")
        product["createdAt"] = safe_get(item, "createdAt") or safe_get(item, "created_at")

        # Store all remaining fields that weren't explicitly extracted
        additional_fields = {}
        extracted_keys = set([
            "usItemId", "itemId", "productId", "sku", "upc", "gtin", "modelNumber", "partNumber",
            "name", "productName", "displayName", "shortDescription", "longDescription", "description",
            "brand", "brandName", "manufacturer", "manufacturerName", "manufacturerNumber",
            "priceInfo", "currentPrice", "listPrice", "price", "currency", "currencyUnit", "currencyCode",
            "displayPrice", "listDisplayPrice", "wasPrice", "wasDisplayPrice", "savingsAmount",
            "savingsDisplayAmount", "savingsPercent", "unitPrice", "unitDisplayPrice", "unitOfMeasure",
            "priceType", "rollback", "clearance", "specialBuy", "reducedPrice", "limitedTimeOffer",
            "rating", "averageRating", "numberOfReviews", "reviewCount", "ratingValue", "ratingCount",
            "starRating", "ratingDistribution",
            "image", "imageInfo", "primaryImage", "images", "imageUrl", "thumbnailUrl", "largeImageUrl",
            "canonicalUrl", "productUrl", "url", "shareUrl", "mobileUrl",
            "seller", "sellerName", "sellerId", "isMarketplace", "isWalmart",
            "availability", "availabilityStatus", "inStock", "stockLevel", "availableQuantity",
            "lowStock", "outOfStock", "backorderable", "preorderable",
            "fulfillmentSummary", "fulfillmentType", "shippingAvailable", "pickupAvailable",
            "deliveryAvailable", "freeShipping", "freePickup", "estimatedDeliveryDays",
            "estimatedShipDate", "readyToShipNow", "twoDayShippingAvailable", "sameDayDeliveryAvailable",
            "storePickupAvailable",
            "variantCriteria", "variants", "hasVariants", "variantCount",
            "badges", "offers", "promotions",
            "category", "categoryId", "categoryName", "categoryPath", "department", "departmentId",
            "specifications", "attributes", "features", "keyFeatures",
            "dimensions", "length", "width", "height", "weight",
            "bundleInfo", "isBundle",
            "relatedItemIds", "frequentlyBoughtTogether", "similarItems", "sponsoredItems",
            "isNew", "isBestSeller", "isFeatured", "isSponsored", "isTwoDayShipping",
            "isPickupToday", "isOnlineOnly", "isStoreOnly",
            "releaseDate", "lastUpdated", "createdAt",
            "id", "title", "type", "status"
        ])

        # Collect any fields not already extracted
        for key, value in item.items():
            if key not in extracted_keys and value is not None:
                additional_fields[key] = value

        if additional_fields:
            product["additionalData"] = additional_fields

        # Remove None values for cleaner output (optional - comment out if you want to keep None values)
        product = {k: v for k, v in product.items() if v is not None or k in ["additionalData", "priceInfo", "rating", "seller", "availability", "fulfillmentSummary", "category", "dimensions", "bundleInfo"]}

        return product

    def extract_products(self, response_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Extract all possible product information from API response.

        Args:
            response_data: Raw API response data

        Returns:
            List of extracted product dictionaries with all available fields
        """
        products = []
        try:
            # Try different possible response structures
            data = response_data.get("data", {})
            
            # Path 1: data.search.searchResult.itemStacks (actual working structure)
            search = data.get("search", {})
            search_result = search.get("searchResult", {}) if isinstance(search, dict) else {}
            
            # Also try direct searchResult for backwards compatibility
            if not search_result:
                search_result = data.get("searchResult", {}) if isinstance(data, dict) else {}
            
            items = []
            
            # Path 1: itemStacks -> itemsV2/items (primary path based on actual response)
            if "itemStacks" in search_result and search_result["itemStacks"]:
                for stack in search_result["itemStacks"]:
                    if isinstance(stack, dict):
                        # Try itemsV2 first (current structure), then items (fallback)
                        stack_items = stack.get("itemsV2") or stack.get("items", [])
                        if isinstance(stack_items, list):
                            items.extend(stack_items)
            
            # Path 2: Direct items in searchResult
            if not items and "items" in search_result:
                items = search_result["items"] if isinstance(search_result["items"], list) else []
            
            # Path 3: Products in searchResult
            if not items and "products" in search_result:
                items = search_result["products"] if isinstance(search_result["products"], list) else []
            
            # Path 4: itemStacks at root level in data
            if not items and "itemStacks" in data:
                for stack in data["itemStacks"] if isinstance(data["itemStacks"], list) else []:
                    if isinstance(stack, dict) and "items" in stack:
                        items.extend(stack["items"] if isinstance(stack["items"], list) else [])
            
            # Path 5: Items at root level in data
            if not items and "items" in data:
                items = data["items"] if isinstance(data["items"], list) else []
            
            # Path 6: Products at root level
            if not items and "products" in data:
                items = data["products"] if isinstance(data["products"], list) else []
            
            # Path 7: Direct items at root level
            if not items and "items" in response_data:
                items = response_data["items"] if isinstance(response_data["items"], list) else []
            
            # Path 8: Check if the entire response is a list
            if not items and isinstance(response_data, list):
                items = response_data

            logger.debug(f"Found {len(items)} items in response")

            # Extract all fields from each item
            for idx, item in enumerate(items):
                if not isinstance(item, dict):
                    logger.warning(f"Skipping non-dict item at index {idx}")
                    continue
                
                try:
                    product = self._extract_all_fields(item)
                    products.append(product)
                except Exception as e:
                    import traceback
                    logger.warning(f"Error extracting product at index {idx}: {type(e).__name__}: {str(e)}")
                    logger.debug(f"Traceback: {traceback.format_exc()}")
                    # Try to extract at least basic fields even if full extraction fails
                    try:
                        basic_product = {
                            "usItemId": item.get("usItemId") or item.get("id"),
                            "name": item.get("name") or item.get("title"),
                            "raw_data": item  # Include raw data as fallback - contains all fields
                        }
                        products.append(basic_product)
                    except:
                        pass

            logger.info(f"Extracted {len(products)} products with all available fields")
            return products

        except Exception as e:
            logger.error(f"Error extracting products: {str(e)}", exc_info=True)
            # Return empty list or try to salvage partial data
            return []

    def save_results(
        self, data: Dict[str, Any], search_params: SearchQueryParams, products: List[Dict[str, Any]]
    ):
        """
        Save results to files.

        Args:
            data: Raw response data
            search_params: Search parameters used
            products: Extracted products list
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        query_safe = search_params.query.replace(" ", "_").lower()
        base_filename = f"walmart_{query_safe}_page{search_params.page}_{timestamp}"

        if self.config.save_json:
            json_path = self.config.output_dir / f"{base_filename}.json"
            output_data = {
                "metadata": {
                    "query": search_params.query,
                    "page": search_params.page,
                    "timestamp": timestamp,
                    "total_products": len(products),
                },
                "raw_response": data,
                "products": products,
            }

            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(output_data, f, indent=2, ensure_ascii=False)

            logger.info(f"Saved JSON to: {json_path}")

        if self.config.save_csv and products:
            try:
                import pandas as pd

                csv_path = self.config.output_dir / f"{base_filename}.csv"
                
                # Flatten nested structures for CSV export
                flattened_products = []
                for product in products:
                    flattened = self._flatten_dict(product.copy(), sep="_")
                    # Convert lists and dicts to JSON strings for CSV
                    for key, value in flattened.items():
                        if isinstance(value, (dict, list)):
                            try:
                                flattened[key] = json.dumps(value, ensure_ascii=False)
                            except (TypeError, ValueError):
                                flattened[key] = str(value)
                    flattened_products.append(flattened)
                
                df = pd.DataFrame(flattened_products)
                df.to_csv(csv_path, index=False, encoding="utf-8")
                logger.info(f"Saved CSV to: {csv_path} ({len(df.columns)} columns)")
            except ImportError:
                logger.warning("pandas not installed, skipping CSV export. Install with: pip install pandas")
            except Exception as e:
                logger.error(f"Failed to save CSV: {str(e)}")
                logger.debug(f"CSV export error details: {str(e)}", exc_info=True)

    def scrape(
        self, query: str, page: int = 1, save_results: bool = True, **kwargs
    ) -> Dict[str, Any]:
        """
        Main scraping method - convenience wrapper.

        Args:
            query: Search query string
            page: Page number (default: 1)
            save_results: Whether to save results to files
            **kwargs: Additional search parameters

        Returns:
            Dictionary containing search results and metadata
        """
        # Build search parameters
        search_params = SearchQueryParams(query=query, page=page, **kwargs)

        # Perform search
        response_data = self.search(search_params)

        # Extract products
        products = self.extract_products(response_data)

        # Save results if requested
        if save_results:
            self.save_results(response_data, search_params, products)

        return {
            "search_params": search_params.model_dump(),
            "products": products,
            "raw_response": response_data,
            "total_products": len(products),
        }


# ============================================================================
# CLI Entry Point
# ============================================================================


def main():
    """Main entry point for CLI usage."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Walmart Product Scraper - Professional scraping tool"
    )
    parser.add_argument("query", help="Search query")
    parser.add_argument("-p", "--page", type=int, default=1, help="Page number (default: 1)")
    parser.add_argument("--output-dir", type=Path, default=Path("output"), help="Output directory")
    parser.add_argument("--save-json", action="store_true", default=True, help="Save as JSON")
    parser.add_argument("--save-csv", action="store_true", help="Save as CSV")
    parser.add_argument("--no-save", action="store_true", help="Don't save results")
    parser.add_argument("--timeout", type=int, default=30, help="Request timeout (seconds)")

    args = parser.parse_args()

    # Create configuration
    config = ScraperConfig(
        output_dir=args.output_dir,
        save_json=args.save_json and not args.no_save,
        save_csv=args.save_csv and not args.no_save,
        timeout=args.timeout,
    )

    # Initialize scraper
    scraper = WalmartProductScraper(config=config)

    try:
        # Perform scrape
        results = scraper.scrape(query=args.query, page=args.page, save_results=not args.no_save)

        # Print summary
        print("\n" + "=" * 60)
        print("SCRAPING RESULTS")
        print("=" * 60)
        print(f"Query: {args.query}")
        print(f"Page: {args.page}")
        print(f"Products found: {results['total_products']}")
        print("=" * 60)

        if not args.no_save:
            print(f"\nResults saved to: {config.output_dir.absolute()}")

    except Exception as e:
        logger.error(f"Scraping failed: {str(e)}")
        raise


if __name__ == "__main__":
    # Example usage
    if len(__import__("sys").argv) == 1:
        # Interactive/demo mode
        logger.info("Running in demo mode")
        scraper = WalmartProductScraper()

        # Example search
        results = scraper.scrape(
            query="wireless headphones",
            page=1,
            save_results=True,
        )

        print(f"\n✅ Scraped {results['total_products']} products")
    else:
        # CLI mode
        main()
