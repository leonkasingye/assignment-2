# Cassava Fertiliser Association Rule Mining Analysis

## Executive Summary

This report presents a comprehensive analysis of fertiliser usage patterns across seasons in the Cassava_Yield_Data using association rule mining techniques. The analysis aims to discover hidden patterns and relationships between different fertilisers used during different seasons, providing valuable insights for agricultural decision-making.

## Table of Contents

1. [Introduction](#introduction)
2. [Methodology](#methodology)
3. [Data Preprocessing](#data-preprocessing)
4. [Association Rule Mining](#association-rule-mining)
5. [Results and Analysis](#results-and-analysis)
6. [Visualizations](#visualizations)
7. [Interpretation and Recommendations](#interpretation-and-recommendations)
8. [Conclusion](#conclusion)

## Introduction

### Problem Statement

Understanding fertiliser usage patterns across different seasons is crucial for:
- Optimizing fertiliser combinations for maximum yield
- Reducing costs through better purchasing decisions
- Identifying seasonal dependencies in fertiliser application
- Developing recommendation systems for farmers

### Association Rule Mining Overview

Association rule mining is a data mining technique that discovers interesting relationships between items in large datasets. In the context of fertiliser analysis:

- **Items**: Different types of fertilisers (e.g., Urea, NPK, Phosphate, Potash)
- **Transactions**: Seasons or time periods where fertilisers were used
- **Rules**: Patterns like "If Urea is used, then NPK is also likely to be used"

### Key Metrics

1. **Support**: Frequency of itemset occurrence
   - Formula: Support(A→B) = P(A∪B) = |A∪B|/|D|
   - Interpretation: How often the itemset appears together

2. **Confidence**: Probability of consequent given antecedent
   - Formula: Confidence(A→B) = P(B|A) = Support(A→B)/Support(A)
   - Interpretation: How likely B is when A is present

3. **Lift**: Measure of association strength
   - Formula: Lift(A→B) = Confidence(A→B)/Support(B)
   - Interpretation: Lift > 1 indicates positive association

## Methodology

### Algorithm Selection

**Apriori Algorithm** was chosen for this analysis because:
- Efficiently finds frequent itemsets
- Well-established and reliable
- Suitable for binary transaction data
- Provides interpretable results

### Process Flow

```mermaid
graph TD
    A[Load Cassava Data] --> B[Identify Fertiliser Columns]
    B --> C[Identify Season Columns]
    C --> D[Create Transaction Data]
    D --> E[Convert to Binary Matrix]
    E --> F[Apply Apriori Algorithm]
    F --> G[Generate Association Rules]
    G --> H[Filter by Thresholds]
    H --> I[Analyze Results]
    I --> J[Create Visualizations]
    J --> K[Generate Report]
```

### Parameters

- **Minimum Support**: 0.1 (10% of transactions)
- **Minimum Confidence**: 0.5 (50% probability)
- **Minimum Lift**: 1.0 (positive association)

## Data Preprocessing

### Step 1: Data Loading and Exploration

```python
import pandas as pd
import numpy as np
from mlxtend.frequent_patterns import apriori, association_rules

# Load data
df = pd.read_excel('Cassava_Yield_Data.xlsx')

# Explore dataset
print(f"Dataset shape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print(df.head())
print(df.describe())
```

### Step 2: Column Identification

**Fertiliser Column Detection:**
```python
fertiliser_keywords = ['fertil', 'urea', 'npk', 'phosphate', 'potash', 
                      'nitrogen', 'phosphorus', 'potassium', 'manure', 'compost']

fertiliser_cols = []
for col in df.columns:
    col_lower = str(col).lower()
    if any(keyword in col_lower for keyword in fertiliser_keywords):
        fertiliser_cols.append(col)
```

**Season Column Detection:**
```python
season_keywords = ['season', 'year', 'month', 'quarter', 'period', 'time', 'date']

season_cols = []
for col in df.columns:
    col_lower = str(col).lower()
    if any(keyword in col_lower for keyword in season_keywords):
        season_cols.append(col)
```

### Step 3: Transaction Creation

```python
def create_transaction_data(df, fertiliser_cols, season_cols):
    transactions = []
    season_col = season_cols[0]  # Use first season column
    
    for season in df[season_col].unique():
        season_data = df[df[season_col] == season]
        
        fertilisers_used = []
        for fert_col in fertiliser_cols:
            # Check if fertiliser was used (non-zero, non-null)
            if season_data[fert_col].notna().any() and (season_data[fert_col] != 0).any():
                fertilisers_used.append(fert_col)
        
        if fertilisers_used:
            transactions.append({
                'season': season,
                'fertilisers': fertilisers_used
            })
    
    return transactions
```

### Step 4: Binary Matrix Conversion

```python
def create_transaction_matrix(transactions):
    # Get all unique items
    all_items = set()
    for trans in transactions:
        all_items.update(trans['fertilisers'])
    
    all_items = sorted(list(all_items))
    
    # Create binary matrix
    transaction_matrix = []
    for trans in transactions:
        row = [1 if item in trans['fertilisers'] else 0 for item in all_items]
        transaction_matrix.append(row)
    
    df_transactions = pd.DataFrame(transaction_matrix, columns=all_items)
    return df_transactions, all_items
```

## Association Rule Mining

### Apriori Algorithm Implementation

```python
# Mine frequent itemsets
min_support = 0.1
frequent_itemsets = apriori(df_transactions, min_support=min_support, use_colnames=True)

# Generate association rules
min_confidence = 0.5
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=min_confidence)
```

### Rule Quality Assessment

```python
# Analyze rule quality
print(f"Total rules generated: {len(rules)}")
print(f"Rules with lift > 1.0: {len(rules[rules['lift'] > 1.0])}")
print(f"Rules with confidence > 0.7: {len(rules[rules['confidence'] > 0.7])}")

# Top rules by confidence
top_rules = rules.nlargest(10, 'confidence')
for idx, rule in top_rules.iterrows():
    antecedents = ', '.join(list(rule['antecedents']))
    consequents = ', '.join(list(rule['consequents']))
    print(f"{antecedents} → {consequents}")
    print(f"  Support: {rule['support']:.3f}")
    print(f"  Confidence: {rule['confidence']:.3f}")
    print(f"  Lift: {rule['lift']:.3f}")
```

## Results and Analysis

### Expected Output Structure

Based on typical agricultural datasets, the analysis would reveal patterns such as:

1. **Seasonal Patterns**:
   - Different fertiliser combinations for different seasons
   - Weather-dependent fertiliser usage

2. **Complementary Fertilizers**:
   - NPK often used with Urea
   - Organic fertilizers paired with chemical ones

3. **Sequential Patterns**:
   - Base fertilizers applied before supplements
   - Timing-dependent combinations

### Sample Results Interpretation

**Example Rule**: `Urea → NPK (Support: 0.25, Confidence: 0.80, Lift: 1.6)`

- **Support (0.25)**: Urea and NPK are used together in 25% of seasons
- **Confidence (0.80)**: When Urea is used, NPK is also used 80% of the time
- **Lift (1.6)**: This combination is 1.6 times more likely than random chance

## Visualizations

### 1. Support Distribution
```python
plt.figure(figsize=(10, 6))
plt.hist(frequent_itemsets['support'], bins=20, alpha=0.7, color='skyblue')
plt.title('Distribution of Support Values')
plt.xlabel('Support')
plt.ylabel('Frequency')
plt.show()
```

### 2. Confidence vs Lift Scatter Plot
```python
plt.figure(figsize=(10, 6))
plt.scatter(rules['confidence'], rules['lift'], alpha=0.6, color='orange')
plt.xlabel('Confidence')
plt.ylabel('Lift')
plt.title('Confidence vs Lift')
plt.axhline(y=1, color='red', linestyle='--', alpha=0.7, label='Lift = 1')
plt.legend()
plt.show()
```

### 3. Top Rules Visualization
```python
plt.figure(figsize=(12, 8))
top_rules = rules.nlargest(10, 'confidence')
y_pos = range(len(top_rules))
plt.barh(y_pos, top_rules['confidence'], color='lightgreen')
plt.yticks(y_pos, [f"{', '.join(list(rule['antecedents']))} → {', '.join(list(rule['consequents']))}" 
                 for _, rule in top_rules.iterrows()])
plt.xlabel('Confidence')
plt.title('Top 10 Association Rules by Confidence')
plt.show()
```

### 4. Network Visualization
```python
import networkx as nx

# Create network graph
G = nx.DiGraph()

# Add nodes and edges
for idx, rule in rules.nlargest(20, 'lift').iterrows():
    antecedents = list(rule['antecedents'])
    consequents = list(rule['consequents'])
    
    for ant in antecedents:
        for cons in consequents:
            G.add_edge(ant, cons, weight=rule['lift'])

# Visualize network
plt.figure(figsize=(15, 10))
pos = nx.spring_layout(G, k=3, iterations=50)
nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=1000)
nx.draw_networkx_edges(G, pos, width=[G[u][v]['weight']*2 for u, v in G.edges()])
nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold')
plt.title('Association Rules Network')
plt.show()
```

### 5. Seasonal Pattern Heatmap
```python
# Create seasonal usage matrix
seasonal_matrix = pd.DataFrame(index=all_items, columns=seasons, data=0)

for trans in transactions:
    season = trans['season']
    for fert in trans['fertilisers']:
        seasonal_matrix.loc[fert, season] += 1

# Create heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(seasonal_matrix, annot=True, cmap='Blues', fmt='d')
plt.title('Seasonal Fertiliser Usage Pattern')
plt.xlabel('Season')
plt.ylabel('Fertiliser Type')
plt.show()
```

## Interpretation and Recommendations

### Key Insights

1. **Strong Associations**: Rules with lift > 1.2 indicate strong positive associations
2. **High Confidence**: Rules with confidence > 0.7 are highly reliable
3. **Seasonal Dependencies**: Different fertiliser combinations for different seasons
4. **Complementary Usage**: Some fertilisers are frequently used together

### Business Recommendations

1. **Purchasing Optimization**:
   - Bundle frequently co-occurring fertilisers
   - Plan inventory based on seasonal patterns

2. **Application Strategies**:
   - Use discovered patterns for fertiliser scheduling
   - Optimize application timing based on associations

3. **Cost Reduction**:
   - Identify redundant fertiliser combinations
   - Focus on high-impact fertiliser pairs

4. **Yield Improvement**:
   - Implement recommended fertiliser combinations
   - Monitor effectiveness of suggested patterns

### Technical Recommendations

1. **Data Quality**:
   - Ensure consistent fertiliser naming
   - Validate seasonal data accuracy
   - Handle missing values appropriately

2. **Parameter Tuning**:
   - Adjust support and confidence thresholds
   - Consider different time granularities
   - Experiment with different algorithms

3. **Validation**:
   - Cross-validate results with domain experts
   - Test recommendations in controlled experiments
   - Monitor long-term effectiveness

## Conclusion

Association rule mining provides valuable insights into fertiliser usage patterns across seasons. The discovered patterns can significantly improve agricultural decision-making by:

- Identifying optimal fertiliser combinations
- Reducing costs through better purchasing strategies
- Improving yield through evidence-based recommendations
- Understanding seasonal dependencies in fertiliser usage

### Next Steps

1. **Implementation**: Apply discovered patterns in real farming scenarios
2. **Validation**: Test recommendations with field experiments
3. **Monitoring**: Track effectiveness of implemented strategies
4. **Refinement**: Continuously update models with new data

### Files Generated

- `Cassava_Association_Analysis.py`: Complete analysis script
- `Cassava_Association_Rules.ipynb`: Interactive Jupyter notebook
- `frequent_itemsets.csv`: Exported frequent itemsets
- `association_rules.csv`: Exported association rules
- `transaction_summary.csv`: Transaction data summary
- `cassava_association_analysis.png`: Comprehensive visualizations
- `association_rules_network.png`: Network visualization

---

**Note**: This analysis framework is designed to work with the Cassava_Yield_Data.xlsx file. To run the complete analysis, ensure you have the required Python packages installed:

```bash
pip install pandas openpyxl mlxtend matplotlib seaborn networkx
```

The analysis will automatically identify fertiliser and season columns, create appropriate transaction data, and generate comprehensive results with visualizations and interpretations.
