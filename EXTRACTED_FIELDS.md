# Walmart Product Scraper - Extracted Fields Documentation

This document lists **ALL possible fields** extracted from Walmart's GraphQL Search API response.

## Overview

The scraper extracts **maximum possible fields** from each product item, including:
- Core identifiers and product information
- Pricing details (current, list, savings, etc.)
- Rating and review information
- Images (multiple sizes)
- Seller and marketplace information
- Availability and stock information
- Fulfillment options (shipping, pickup, delivery)
- Product variants
- Badges and promotions
- Categories and departments
- Specifications and attributes
- Dimensions and weight
- Bundle information
- Related products
- Additional metadata

---

## Field Categories

### 1. Core Identifiers
| Field | Type | Description |
|-------|------|-------------|
| `usItemId` | string | Walmart US item ID (primary identifier) |
| `itemId` | string | Item ID |
| `productId` | string | Product ID |
| `sku` | string | Stock Keeping Unit |
| `upc` | string | Universal Product Code |
| `gtin` | string | Global Trade Item Number |
| `modelNumber` | string | Manufacturer model number |
| `partNumber` | string | Part number |

### 2. Basic Product Information
| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Product name/title |
| `productName` | string | Product name (alias) |
| `displayName` | string | Display name |
| `shortDescription` | string | Short product description |
| `longDescription` | string | Full product description |
| `description` | string | Product description |

### 3. Brand and Manufacturer
| Field | Type | Description |
|-------|------|-------------|
| `brand` | string | Brand name |
| `brandName` | string | Brand name (alias) |
| `manufacturer` | string | Manufacturer name |
| `manufacturerName` | string | Manufacturer name (alias) |
| `manufacturerNumber` | string | Manufacturer part number |

### 4. Pricing Information
| Field | Type | Description |
|-------|------|-------------|
| `price` | float | Current price |
| `currency` | string | Currency code (e.g., USD) |
| `currencyUnit` | string | Currency unit |
| `currencyCode` | string | Currency code (alias) |
| `displayPrice` | string | Formatted display price |
| `listPrice` | float | Original/list price |
| `listDisplayPrice` | string | Formatted list price |
| `wasPrice` | float | Previous price |
| `wasDisplayPrice` | string | Formatted previous price |
| `savingsAmount` | float | Savings amount |
| `savingsDisplayAmount` | string | Formatted savings amount |
| `savingsPercent` | float | Savings percentage |
| `unitPrice` | float | Price per unit |
| `unitDisplayPrice` | string | Formatted unit price |
| `unitOfMeasure` | string | Unit of measure (e.g., "per lb") |
| `priceType` | string | Price type |
| `rollback` | boolean | Whether price is rolled back |
| `clearance` | boolean | Whether item is on clearance |
| `specialBuy` | boolean | Whether it's a special buy |
| `reducedPrice` | boolean | Whether price is reduced |
| `limitedTimeOffer` | boolean | Whether it's a limited time offer |
| `priceInfo` | object | Complete price information object |

### 5. Rating and Reviews
| Field | Type | Description |
|-------|------|-------------|
| `averageRating` | float | Average rating (0-5) |
| `rating` | float | Rating (alias) |
| `numberOfReviews` | integer | Total number of reviews |
| `reviewCount` | integer | Review count (alias) |
| `ratingValue` | float | Rating value |
| `ratingCount` | integer | Number of ratings |
| `starRating` | float | Star rating |
| `ratingDistribution` | object | Rating distribution by stars |
| `rating` | object | Complete rating information object |

### 6. Images
| Field | Type | Description |
|-------|------|-------------|
| `imageUrl` | string | Primary image URL |
| `thumbnailUrl` | string | Thumbnail image URL |
| `largeImageUrl` | string | Large image URL |
| `primaryImage` | object | Primary image object with all sizes |
| `images` | array | Array of all image URLs |
| `imageInfo` | array | Array of image objects with metadata |
| `image` | object | Image information object |

### 7. URLs
| Field | Type | Description |
|-------|------|-------------|
| `canonicalUrl` | string | Canonical product URL |
| `productUrl` | string | Product URL (alias) |
| `url` | string | Product URL (alias) |
| `shareUrl` | string | Shareable URL |
| `mobileUrl` | string | Mobile-optimized URL |

### 8. Seller Information
| Field | Type | Description |
|-------|------|-------------|
| `sellerName` | string | Seller name |
| `sellerId` | string | Seller ID |
| `isMarketplace` | boolean | Whether sold by marketplace seller |
| `isWalmart` | boolean | Whether sold by Walmart |
| `seller` | object | Complete seller information object |

### 9. Availability
| Field | Type | Description |
|-------|------|-------------|
| `availabilityStatus` | string | Availability status (e.g., "IN_STOCK", "OUT_OF_STOCK") |
| `inStock` | boolean | Whether item is in stock |
| `stockLevel` | string | Stock level indicator |
| `availableQuantity` | integer | Available quantity |
| `lowStock` | boolean | Whether stock is low |
| `outOfStock` | boolean | Whether item is out of stock |
| `backorderable` | boolean | Whether item can be backordered |
| `preorderable` | boolean | Whether item is available for preorder |
| `availability` | object | Complete availability information object |

### 10. Fulfillment Options
| Field | Type | Description |
|-------|------|-------------|
| `fulfillmentType` | string | Fulfillment type |
| `shippingAvailable` | boolean | Whether shipping is available |
| `pickupAvailable` | boolean | Whether store pickup is available |
| `deliveryAvailable` | boolean | Whether delivery is available |
| `freeShipping` | boolean | Whether free shipping is available |
| `freePickup` | boolean | Whether free pickup is available |
| `estimatedDeliveryDays` | integer | Estimated delivery days |
| `estimatedShipDate` | string | Estimated ship date |
| `readyToShipNow` | boolean | Whether ready to ship immediately |
| `twoDayShippingAvailable` | boolean | Whether 2-day shipping is available |
| `sameDayDeliveryAvailable` | boolean | Whether same-day delivery is available |
| `storePickupAvailable` | boolean | Whether store pickup is available |
| `fulfillmentSummary` | object | Complete fulfillment information object |

### 11. Product Variants
| Field | Type | Description |
|-------|------|-------------|
| `variantCriteria` | array | Array of variant criteria (size, color, etc.) |
| `variants` | array | Array of variant objects |
| `hasVariants` | boolean | Whether product has variants |
| `variantCount` | integer | Number of variants |

### 12. Badges and Promotions
| Field | Type | Description |
|-------|------|-------------|
| `badges` | array | Array of badge objects |
| `offers` | array | Array of offer/promotion objects |
| `promotions` | array | Array of promotion strings/objects |

### 13. Categories
| Field | Type | Description |
|-------|------|-------------|
| `categoryId` | string | Category ID |
| `categoryName` | string | Category name |
| `categoryPath` | array | Category path (breadcrumbs) |
| `department` | string | Department name |
| `departmentId` | string | Department ID |
| `category` | object | Complete category information object |

### 14. Specifications and Attributes
| Field | Type | Description |
|-------|------|-------------|
| `specifications` | array | Array of specification objects |
| `attributes` | object | Dictionary of product attributes |
| `features` | array | Array of product features |
| `keyFeatures` | array | Key features (alias) |

### 15. Dimensions and Weight
| Field | Type | Description |
|-------|------|-------------|
| `length` | float | Product length |
| `width` | float | Product width |
| `height` | float | Product height |
| `weight` | float | Product weight |
| `dimensions` | object | Complete dimensions object |

### 16. Bundle Information
| Field | Type | Description |
|-------|------|-------------|
| `isBundle` | boolean | Whether product is a bundle |
| `bundleInfo` | object | Complete bundle information object |

### 17. Related Products
| Field | Type | Description |
|-------|------|-------------|
| `relatedItemIds` | array | Array of related item IDs |
| `frequentlyBoughtTogether` | array | Items frequently bought together |
| `similarItems` | array | Similar items |
| `sponsoredItems` | array | Sponsored items |

### 18. Additional Flags
| Field | Type | Description |
|-------|------|-------------|
| `isNew` | boolean | Whether product is new |
| `isBestSeller` | boolean | Whether product is a best seller |
| `isFeatured` | boolean | Whether product is featured |
| `isSponsored` | boolean | Whether product is sponsored |
| `isTwoDayShipping` | boolean | Whether 2-day shipping applies |
| `isPickupToday` | boolean | Whether pickup is available today |
| `isOnlineOnly` | boolean | Whether product is online only |
| `isStoreOnly` | boolean | Whether product is store only |

### 19. Timestamps
| Field | Type | Description |
|-------|------|-------------|
| `releaseDate` | string | Product release date |
| `lastUpdated` | string | Last update timestamp |
| `createdAt` | string | Creation timestamp |

### 20. Additional Data
| Field | Type | Description |
|-------|------|-------------|
| `additionalData` | object | Catch-all for any other fields not explicitly extracted |

---

## Output Formats

### JSON Output
All fields are preserved in their original structure, including nested objects and arrays.

### CSV Output
Nested structures are flattened using underscore separators (e.g., `priceInfo_currentPrice_price`).
Complex objects (dicts, arrays) are serialized as JSON strings for CSV compatibility.

---

## Usage Example

```python
from products_scraping import WalmartProductScraper

# Initialize scraper
scraper = WalmartProductScraper()

# Search for products
results = scraper.scrape(query="laptop", page=1, save_results=True)

# Access extracted products
for product in results["products"]:
    print(f"Name: {product['name']}")
    print(f"Price: {product['displayPrice']}")
    print(f"Rating: {product['averageRating']} ({product['reviewCount']} reviews)")
    print(f"In Stock: {product['inStock']}")
    print(f"Free Shipping: {product['freeShipping']}")
    print(f"All available fields: {list(product.keys())}")
```

---

## Notes

- Not all fields may be present in every product - fields are extracted when available
- Some fields are aliases (e.g., `name` and `productName`, `rating` and `averageRating`)
- Nested objects like `priceInfo`, `rating`, `seller`, `availability`, etc. are stored both as individual fields AND as complete objects
- The `additionalData` field captures any fields not explicitly listed above
- CSV export automatically flattens nested structures for better compatibility with spreadsheet applications

