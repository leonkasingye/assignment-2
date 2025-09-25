# Cassava Fertiliser Association Rule Mining Analysis

## Overview

This project implements association rule mining to discover patterns in fertiliser usage across seasons using the Cassava_Yield_Data.xlsx dataset. The analysis uses the Apriori algorithm to find frequent itemsets and generate association rules that reveal relationships between different fertilisers used during different seasons.

## Files Included

### Core Analysis Files
- **`Cassava_Association_Analysis.py`** - Complete Python script for association rule mining
- **`Cassava_Association_Rules.ipynb`** - Interactive Jupyter notebook with step-by-step analysis
- **`Cassava_Association_Analysis_Report.md`** - Comprehensive technical report and methodology

### Documentation
- **`Association_Rule_Mining_Process.txt`** - Visual ASCII representation of the analysis process
- **`README.md`** - This file with setup and usage instructions

### Data Files
- **`Cassava_Yield_Data.xlsx`** - Original dataset (provided by user)

## Methodology

### Association Rule Mining Concepts

1. **Support**: Frequency of itemset occurrence in the dataset
   - Formula: Support(A→B) = P(A∪B) = |A∪B|/|D|
   - Range: 0.0 to 1.0

2. **Confidence**: Probability of consequent given antecedent
   - Formula: Confidence(A→B) = P(B|A) = Support(A→B)/Support(A)
   - Range: 0.0 to 1.0

3. **Lift**: Measure of association strength
   - Formula: Lift(A→B) = Confidence(A→B)/Support(B)
   - Interpretation: >1.0 = positive association, <1.0 = negative association

### Algorithm Used

**Apriori Algorithm** - Efficiently finds frequent itemsets by:
- Generating candidate itemsets
- Counting support for each candidate
- Pruning infrequent itemsets
- Iterating until no more frequent itemsets can be found

### Parameters

- **Minimum Support**: 0.1 (10% of transactions)
- **Minimum Confidence**: 0.5 (50% probability)
- **Minimum Lift**: 1.0 (positive association)

## Setup Instructions

### Prerequisites

```bash
pip install pandas openpyxl mlxtend matplotlib seaborn networkx jupyter
```

### Running the Analysis

#### Option 1: Python Script
```bash
python Cassava_Association_Analysis.py
```

#### Option 2: Jupyter Notebook
```bash
jupyter notebook Cassava_Association_Rules.ipynb
```

## Expected Outputs

### Generated Files
- **`frequent_itemsets.csv`** - All frequent itemsets meeting support threshold
- **`association_rules.csv`** - All association rules meeting confidence threshold
- **`transaction_summary.csv`** - Summary of transaction data
- **`cassava_association_analysis.png`** - Comprehensive visualization dashboard

### Analysis Results

The analysis will identify:
1. **Fertiliser Columns**: Automatically detect columns containing fertiliser data
2. **Season Columns**: Identify time/season-related columns
3. **Transaction Data**: Convert raw data into transaction format
4. **Frequent Itemsets**: Itemsets that appear together frequently
5. **Association Rules**: Patterns showing fertiliser relationships

### Sample Results Interpretation

**Example Rule**: `Urea → NPK (Support: 0.25, Confidence: 0.80, Lift: 1.6)`

- **Support (0.25)**: Urea and NPK are used together in 25% of seasons
- **Confidence (0.80)**: When Urea is used, NPK is also used 80% of the time
- **Lift (1.6)**: This combination is 1.6 times more likely than random chance

## Key Insights Expected

### Seasonal Patterns
- Different fertiliser combinations for different seasons
- Weather-dependent fertiliser usage patterns

### Complementary Fertilizers
- NPK often used with Urea
- Organic fertilizers paired with chemical ones
- Sequential application patterns

### Business Applications
- **Purchasing Optimization**: Bundle frequently co-occurring fertilisers
- **Application Strategies**: Use discovered patterns for fertiliser scheduling
- **Cost Reduction**: Identify redundant fertiliser combinations
- **Yield Improvement**: Implement recommended fertiliser combinations

## Visualizations Included

1. **Support Distribution**: Histogram of support values
2. **Confidence vs Lift**: Scatter plot showing rule quality
3. **Top Rules**: Bar chart of highest confidence rules
4. **Seasonal Patterns**: Heatmap of fertiliser usage by season
5. **Itemset Length Distribution**: Frequency of itemset sizes
6. **Individual Fertiliser Frequency**: Usage frequency of each fertiliser type

## Technical Details

### Data Preprocessing
1. **Column Identification**: Automatic detection of fertiliser and season columns
2. **Transaction Creation**: Convert raw data to transaction format
3. **Binary Matrix**: Create binary matrix for association rule mining
4. **Quality Checks**: Handle missing values and data validation

### Algorithm Implementation
1. **Apriori Algorithm**: Find frequent itemsets efficiently
2. **Rule Generation**: Create association rules from frequent itemsets
3. **Quality Filtering**: Filter rules by confidence and lift thresholds
4. **Statistical Analysis**: Calculate comprehensive rule statistics

### Validation Methods
1. **Threshold Tuning**: Adjust support and confidence parameters
2. **Cross-Validation**: Validate results with domain knowledge
3. **Statistical Tests**: Assess rule significance and reliability

## Troubleshooting

### Common Issues

1. **No Libraries Available**
   - Solution: Install required packages using pip
   - Command: `pip install pandas openpyxl mlxtend matplotlib seaborn`

2. **No Fertiliser Columns Found**
   - Solution: Check column names in the Excel file
   - Ensure columns contain keywords like 'fertil', 'urea', 'npk', etc.

3. **No Season Columns Found**
   - Solution: Verify time-related columns exist
   - Look for columns with 'season', 'year', 'month', etc.

4. **No Association Rules Generated**
   - Solution: Lower support or confidence thresholds
   - Check data quality and fertiliser usage patterns

### Performance Optimization

1. **Large Datasets**: Use FP-Growth algorithm for better performance
2. **Memory Issues**: Process data in chunks or reduce transaction size
3. **Slow Execution**: Adjust support threshold or use sampling

## Future Enhancements

1. **Advanced Algorithms**: Implement FP-Growth and Eclat algorithms
2. **Temporal Analysis**: Include time-series analysis for seasonal trends
3. **Machine Learning**: Integrate with recommendation systems
4. **Real-time Processing**: Develop streaming analysis capabilities
5. **Interactive Dashboards**: Create web-based visualization tools

## Contact and Support

For questions or issues with this analysis:
- Review the comprehensive report in `Cassava_Association_Analysis_Report.md`
- Check the process visualization in `Association_Rule_Mining_Process.txt`
- Run the interactive notebook `Cassava_Association_Rules.ipynb`

## License

This analysis framework is provided for educational and research purposes. Please ensure you have appropriate permissions to use the Cassava_Yield_Data.xlsx dataset.
