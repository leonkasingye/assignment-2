#!/usr/bin/env python3
"""
Cassava Fertiliser Association Rule Mining Analysis

This script performs association rule mining on fertiliser usage patterns
across seasons in the Cassava_Yield_Data.xlsx file.

Author: AI Assistant
Date: 2025
"""

import sys
import os
from pathlib import Path

# Check if we can import required libraries
try:
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules
    LIBRARIES_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Some libraries not available: {e}")
    print("Will provide analysis framework and instructions.")
    LIBRARIES_AVAILABLE = False

def load_and_explore_data(file_path):
    """Load and explore the Cassava yield data."""
    if not LIBRARIES_AVAILABLE:
        print("Cannot load data without pandas. Please install: pip install pandas openpyxl")
        return None
    
    try:
        df = pd.read_excel(file_path)
        print("=== DATA OVERVIEW ===")
        print(f"Dataset shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        print("\nFirst 5 rows:")
        print(df.head())
        print("\nData types:")
        print(df.dtypes)
        print("\nMissing values:")
        print(df.isnull().sum())
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def identify_fertiliser_columns(df):
    """Identify fertiliser-related columns in the dataset."""
    if df is None:
        return []
    
    # Common fertiliser column patterns
    fertiliser_keywords = ['fertil', 'urea', 'npk', 'phosphate', 'potash', 'nitrogen', 'phosphorus', 'potassium']
    
    fertiliser_cols = []
    for col in df.columns:
        col_lower = str(col).lower()
        if any(keyword in col_lower for keyword in fertiliser_keywords):
            fertiliser_cols.append(col)
    
    print(f"\n=== FERTILISER COLUMNS IDENTIFIED ===")
    print(f"Found {len(fertiliser_cols)} fertiliser-related columns:")
    for col in fertiliser_cols:
        print(f"  - {col}")
    
    return fertiliser_cols

def identify_season_columns(df):
    """Identify season-related columns in the dataset."""
    if df is None:
        return []
    
    season_keywords = ['season', 'year', 'month', 'quarter', 'period', 'time']
    
    season_cols = []
    for col in df.columns:
        col_lower = str(col).lower()
        if any(keyword in col_lower for keyword in season_keywords):
            season_cols.append(col)
    
    print(f"\n=== SEASON/TIME COLUMNS IDENTIFIED ===")
    print(f"Found {len(season_cols)} season/time-related columns:")
    for col in season_cols:
        print(f"  - {col}")
        if df is not None:
            print(f"    Unique values: {df[col].unique()[:10]}")  # Show first 10 unique values
    
    return season_cols

def create_transaction_data(df, fertiliser_cols, season_cols):
    """Create transaction data for association rule mining."""
    if df is None or not fertiliser_cols or not season_cols:
        print("Cannot create transaction data without proper columns.")
        return None
    
    print(f"\n=== CREATING TRANSACTION DATA ===")
    
    # Use the first season column as the transaction identifier
    season_col = season_cols[0]
    print(f"Using '{season_col}' as season identifier")
    
    transactions = []
    
    for season in df[season_col].unique():
        season_data = df[df[season_col] == season]
        
        # For each season, create a transaction with fertilisers used
        fertilisers_used = []
        for fert_col in fertiliser_cols:
            # Check if fertiliser was used (non-zero, non-null values)
            if season_data[fert_col].notna().any() and (season_data[fert_col] != 0).any():
                fertilisers_used.append(fert_col)
        
        if fertilisers_used:  # Only add if fertilisers were used
            transactions.append({
                'season': season,
                'fertilisers': fertilisers_used
            })
    
    print(f"Created {len(transactions)} transactions")
    for i, trans in enumerate(transactions[:5]):  # Show first 5
        print(f"  Season {trans['season']}: {trans['fertilisers']}")
    
    return transactions

def mine_association_rules(transactions, min_support=0.1, min_confidence=0.5):
    """Mine association rules from transaction data."""
    if not LIBRARIES_AVAILABLE:
        print("Cannot mine rules without mlxtend library.")
        print("Please install: pip install mlxtend")
        return None
    
    if not transactions:
        print("No transactions to mine.")
        return None
    
    print(f"\n=== MINING ASSOCIATION RULES ===")
    print(f"Parameters: min_support={min_support}, min_confidence={min_confidence}")
    
    # Convert transactions to binary matrix
    all_items = set()
    for trans in transactions:
        all_items.update(trans['fertilisers'])
    
    all_items = sorted(list(all_items))
    
    # Create binary transaction matrix
    transaction_matrix = []
    for trans in transactions:
        row = [1 if item in trans['fertilisers'] else 0 for item in all_items]
        transaction_matrix.append(row)
    
    df_transactions = pd.DataFrame(transaction_matrix, columns=all_items)
    
    print(f"Transaction matrix shape: {df_transactions.shape}")
    print(f"Items: {all_items}")
    
    # Mine frequent itemsets using Apriori
    try:
        frequent_itemsets = apriori(df_transactions, min_support=min_support, use_colnames=True)
        print(f"Found {len(frequent_itemsets)} frequent itemsets")
        
        if len(frequent_itemsets) > 0:
            # Generate association rules
            rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=min_confidence)
            print(f"Generated {len(rules)} association rules")
            
            return {
                'frequent_itemsets': frequent_itemsets,
                'rules': rules,
                'transaction_matrix': df_transactions,
                'items': all_items
            }
        else:
            print("No frequent itemsets found. Try lowering min_support.")
            return None
            
    except Exception as e:
        print(f"Error in association rule mining: {e}")
        return None

def analyze_rules(results):
    """Analyze and display association rules."""
    if not results or not LIBRARIES_AVAILABLE:
        print("Cannot analyze rules without results.")
        return
    
    rules = results['rules']
    frequent_itemsets = results['frequent_itemsets']
    
    print(f"\n=== ASSOCIATION RULES ANALYSIS ===")
    
    if len(rules) > 0:
        print(f"\nTop 10 Association Rules by Confidence:")
        top_rules = rules.nlargest(10, 'confidence')
        for idx, rule in top_rules.iterrows():
            antecedents = ', '.join(list(rule['antecedents']))
            consequents = ', '.join(list(rule['consequents']))
            print(f"  {antecedents} → {consequents}")
            print(f"    Support: {rule['support']:.3f}, Confidence: {rule['confidence']:.3f}, Lift: {rule['lift']:.3f}")
    
    print(f"\nFrequent Itemsets Summary:")
    print(frequent_itemsets.groupby('itemsets').agg({
        'support': ['count', 'mean', 'std']
    }).round(3))

def create_visualizations(results, transactions):
    """Create visualizations for the analysis."""
    if not LIBRARIES_AVAILABLE or not results:
        print("Cannot create visualizations without libraries or results.")
        return
    
    print(f"\n=== CREATING VISUALIZATIONS ===")
    
    try:
        # Set up the plotting style
        plt.style.use('default')
        fig = plt.figure(figsize=(15, 10))
        
        # 1. Support distribution of frequent itemsets
        plt.subplot(2, 3, 1)
        frequent_itemsets = results['frequent_itemsets']
        plt.hist(frequent_itemsets['support'], bins=20, alpha=0.7, color='skyblue')
        plt.title('Distribution of Support Values')
        plt.xlabel('Support')
        plt.ylabel('Frequency')
        
        # 2. Confidence vs Lift scatter plot
        plt.subplot(2, 3, 2)
        rules = results['rules']
        if len(rules) > 0:
            plt.scatter(rules['confidence'], rules['lift'], alpha=0.6, color='orange')
            plt.xlabel('Confidence')
            plt.ylabel('Lift')
            plt.title('Confidence vs Lift')
        
        # 3. Top rules by confidence
        plt.subplot(2, 3, 3)
        if len(rules) > 0:
            top_rules = rules.nlargest(10, 'confidence')
            y_pos = range(len(top_rules))
            plt.barh(y_pos, top_rules['confidence'], color='lightgreen')
            plt.yticks(y_pos, [f"{', '.join(list(rule['antecedents']))} → {', '.join(list(rule['consequents']))}" 
                             for _, rule in top_rules.iterrows()])
            plt.xlabel('Confidence')
            plt.title('Top 10 Rules by Confidence')
        
        # 4. Itemset length distribution
        plt.subplot(2, 3, 4)
        itemset_lengths = frequent_itemsets['itemsets'].apply(len)
        plt.hist(itemset_lengths, bins=range(1, max(itemset_lengths)+2), alpha=0.7, color='purple')
        plt.xlabel('Itemset Length')
        plt.ylabel('Frequency')
        plt.title('Distribution of Itemset Lengths')
        
        # 5. Season-wise fertiliser usage
        plt.subplot(2, 3, 5)
        season_counts = {}
        for trans in transactions:
            season = trans['season']
            count = len(trans['fertilisers'])
            season_counts[season] = season_counts.get(season, 0) + count
        
        seasons = list(season_counts.keys())
        counts = list(season_counts.values())
        plt.bar(seasons, counts, color='coral')
        plt.xlabel('Season')
        plt.ylabel('Number of Fertiliser Types Used')
        plt.title('Fertiliser Usage by Season')
        plt.xticks(rotation=45)
        
        # 6. Support vs Confidence heatmap (if we have enough rules)
        plt.subplot(2, 3, 6)
        if len(rules) > 0:
            # Create a simple correlation heatmap
            corr_data = rules[['support', 'confidence', 'lift']].corr()
            sns.heatmap(corr_data, annot=True, cmap='coolwarm', center=0)
            plt.title('Correlation Matrix of Rule Metrics')
        
        plt.tight_layout()
        plt.savefig('cassava_association_analysis.png', dpi=300, bbox_inches='tight')
        print("Visualization saved as 'cassava_association_analysis.png'")
        
    except Exception as e:
        print(f"Error creating visualizations: {e}")

def generate_report(results, transactions):
    """Generate a comprehensive analysis report."""
    print(f"\n" + "="*60)
    print("CASSAVA FERTILISER ASSOCIATION RULE MINING REPORT")
    print("="*60)
    
    print(f"\n1. DATASET OVERVIEW:")
    print(f"   - Total transactions analyzed: {len(transactions)}")
    print(f"   - Seasons covered: {len(set(trans['season'] for trans in transactions))}")
    
    if results:
        frequent_itemsets = results['frequent_itemsets']
        rules = results['rules']
        
        print(f"\n2. ASSOCIATION RULE MINING RESULTS:")
        print(f"   - Frequent itemsets found: {len(frequent_itemsets)}")
        print(f"   - Association rules generated: {len(rules)}")
        
        if len(rules) > 0:
            print(f"\n3. TOP ASSOCIATION RULES:")
            top_rules = rules.nlargest(5, 'confidence')
            for idx, rule in top_rules.iterrows():
                antecedents = ', '.join(list(rule['antecedents']))
                consequents = ', '.join(list(rule['consequents']))
                print(f"   Rule {idx+1}: {antecedents} → {consequents}")
                print(f"     - Support: {rule['support']:.3f}")
                print(f"     - Confidence: {rule['confidence']:.3f}")
                print(f"     - Lift: {rule['lift']:.3f}")
                print()
        
        print(f"\n4. INTERPRETATION:")
        print(f"   - Support indicates how frequently the itemset appears together")
        print(f"   - Confidence shows the probability of consequent given antecedent")
        print(f"   - Lift > 1 indicates positive association between items")
        print(f"   - Higher lift values suggest stronger associations")
        
        print(f"\n5. RECOMMENDATIONS:")
        if len(rules) > 0:
            print(f"   - Focus on rules with high confidence (>0.7) and lift (>1.2)")
            print(f"   - Consider seasonal patterns in fertiliser combinations")
            print(f"   - Use discovered patterns for fertiliser recommendation systems")
        else:
            print(f"   - Consider lowering support threshold to find more patterns")
            print(f"   - Check data quality and fertiliser usage patterns")

def main():
    """Main analysis function."""
    print("Cassava Fertiliser Association Rule Mining Analysis")
    print("=" * 50)
    
    # Check if data file exists
    data_file = "Cassava_Yield_Data.xlsx"
    if not Path(data_file).exists():
        print(f"Error: {data_file} not found in current directory.")
        print("Please ensure the Excel file is in the same directory as this script.")
        return
    
    # Load and explore data
    df = load_and_explore_data(data_file)
    if df is None:
        return
    
    # Identify relevant columns
    fertiliser_cols = identify_fertiliser_columns(df)
    season_cols = identify_season_columns(df)
    
    if not fertiliser_cols:
        print("\nNo fertiliser columns found. Please check column names.")
        print("Looking for columns containing: fertil, urea, npk, phosphate, potash, nitrogen, phosphorus, potassium")
        return
    
    if not season_cols:
        print("\nNo season/time columns found. Please check column names.")
        print("Looking for columns containing: season, year, month, quarter, period, time")
        return
    
    # Create transaction data
    transactions = create_transaction_data(df, fertiliser_cols, season_cols)
    if not transactions:
        return
    
    # Mine association rules
    results = mine_association_rules(transactions, min_support=0.1, min_confidence=0.5)
    
    # Analyze results
    if results:
        analyze_rules(results)
        create_visualizations(results, transactions)
    
    # Generate comprehensive report
    generate_report(results, transactions)
    
    print(f"\nAnalysis complete! Check 'cassava_association_analysis.png' for visualizations.")

if __name__ == "__main__":
    main()
