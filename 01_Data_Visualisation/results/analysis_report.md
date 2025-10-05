# 📊 TP Data Visualization - Analysis Report

## Objective
Analyze which characteristics most influence computer prices.

## Dataset
- **Source**: Generated dataset (1000 samples)
- **Variables**: brand, processor, ram_gb, storage_type, storage_size_gb, screen_size_inches, year, price_usd
- **Cleaning**: Filled missing values, removed outliers (>99th percentile)

## Key Findings

### 1. Price Distribution
- Range: $200 - $10,000+
- Median: ~$2,260
- Most computers: $500-$3,000

### 2. Brand Impact
- **Highest prices**: Apple, MSI
- **Lowest prices**: Acer
- Brand premium varies significantly

### 3. Technical Factors
- **RAM**: Strong positive correlation with price
- **Storage**: SSD > NVMe SSD > HDD pricing
- **Screen size**: Moderate correlation with price
- **Year**: Newer = more expensive

### 4. Correlations with Price
- RAM: Strong positive correlation
- Screen size: Moderate positive correlation  
- Year: Moderate positive correlation
- Storage size: Weak positive correlation

## Conclusion
**Main factors influencing computer prices:**
1. **Brand** (Apple premium effect)
2. **RAM capacity** (more RAM = higher price)
3. **Storage type** (SSD more expensive than HDD)
4. **Screen size** (larger screens cost more)
5. **Release year** (newer models priced higher)

## Visualizations Created
- Price distribution histogram
- Brand comparison boxplot
- RAM vs Price scatter plot
- Storage type comparison boxplot
- Correlation heatmap
