"""
GDP Data Analysis Script

This script provides comprehensive analysis and exploration of GDP-related datasets
from the societal_buffer_v2 directory, including:
- Maddison GDP per capita historical data
- World Bank WDI GDP indicators

Author: Data Analysis Team
Date: December 2025
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sys
from pathlib import Path

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', 50)

# Configuration
DATA_DIR = Path('../../societal_buffer_v2')
OUTPUT_DIR = Path('output')
OUTPUT_DIR.mkdir(exist_ok=True)


class GDPDataAnalyzer:
    """Comprehensive GDP data analysis class"""
    
    def __init__(self, data_dir):
        """Initialize the analyzer with data directory"""
        self.data_dir = Path(data_dir)
        self.maddison_gdp = None
        self.wdi_data = None
        self.wdi_series = None
        self.wdi_country = None
        
    def load_data(self):
        """Load all GDP-related datasets"""
        print("Loading datasets...")
        print("-" * 60)
        
        # Load Maddison GDP
        try:
            self.maddison_gdp = pd.read_csv(self.data_dir / 'maddison_gdp.csv')
            print(f"✓ Maddison GDP: {self.maddison_gdp.shape}")
        except Exception as e:
            print(f"✗ Error loading Maddison GDP: {e}")
        
        # Load WDI data
        try:
            self.wdi_data = pd.read_csv(self.data_dir / 'wdi_data.csv')
            print(f"✓ WDI Data: {self.wdi_data.shape}")
        except Exception as e:
            print(f"✗ Error loading WDI Data: {e}")
        
        # Load WDI metadata
        try:
            self.wdi_series = pd.read_csv(self.data_dir / 'wdi_series_metadata.csv')
            print(f"✓ WDI Series Metadata: {self.wdi_series.shape}")
        except Exception as e:
            print(f"✗ Error loading WDI Series: {e}")
        
        try:
            self.wdi_country = pd.read_csv(self.data_dir / 'wdi_country_metadata.csv')
            print(f"✓ WDI Country Metadata: {self.wdi_country.shape}")
        except Exception as e:
            print(f"✗ Error loading WDI Country: {e}")
        
        print("-" * 60)
        print("Data loading complete!\n")
    
    def analyze_maddison_gdp(self):
        """Analyze Maddison GDP dataset"""
        if self.maddison_gdp is None:
            print("Maddison GDP data not loaded!")
            return
        
        print("\n" + "=" * 80)
        print("MADDISON GDP PER CAPITA ANALYSIS")
        print("=" * 80)
        
        df = self.maddison_gdp
        
        # Basic info
        print("\n1. Dataset Overview:")
        print(f"   Total records: {len(df):,}")
        print(f"   Countries: {df['Entity'].nunique()}")
        print(f"   Year range: {df['Year'].min()} - {df['Year'].max()}")
        print(f"   Time span: {df['Year'].max() - df['Year'].min()} years")
        
        # Data quality
        print("\n2. Data Quality:")
        missing = df['GDP_per_capita'].isnull().sum()
        print(f"   Missing GDP values: {missing} ({missing/len(df)*100:.2f}%)")
        print(f"   Complete records: {len(df.dropna())} ({len(df.dropna())/len(df)*100:.2f}%)")
        
        # Statistical summary
        print("\n3. GDP Per Capita Statistics:")
        print(f"   Mean: ${df['GDP_per_capita'].mean():,.2f}")
        print(f"   Median: ${df['GDP_per_capita'].median():,.2f}")
        print(f"   Std Dev: ${df['GDP_per_capita'].std():,.2f}")
        print(f"   Min: ${df['GDP_per_capita'].min():,.2f}")
        print(f"   Max: ${df['GDP_per_capita'].max():,.2f}")
        
        # Top countries
        latest_year = df['Year'].max()
        latest_data = df[df['Year'] == latest_year].sort_values('GDP_per_capita', ascending=False)
        print(f"\n4. Top 10 Countries by GDP per Capita ({latest_year}):")
        for idx, row in latest_data.head(10).iterrows():
            print(f"   {row['Entity']:30s} ${row['GDP_per_capita']:,.2f}")
        
        # Countries with most historical data
        print("\n5. Countries with Most Historical Data:")
        country_counts = df['Entity'].value_counts().head(10)
        for country, count in country_counts.items():
            print(f"   {country:30s} {count} years")
        
        # Growth analysis
        df_sorted = df.sort_values(['Entity', 'Year'])
        df_sorted['GDP_growth_rate'] = df_sorted.groupby('Entity')['GDP_per_capita'].pct_change() * 100
        
        print("\n6. Growth Rate Statistics:")
        print(f"   Mean growth rate: {df_sorted['GDP_growth_rate'].mean():.2f}%")
        print(f"   Median growth rate: {df_sorted['GDP_growth_rate'].median():.2f}%")
        print(f"   Std deviation: {df_sorted['GDP_growth_rate'].std():.2f}%")
        
        # Recent trends (2000+)
        recent = df[df['Year'] >= 2000]
        print(f"\n7. Recent Era (2000+):")
        print(f"   Records: {len(recent):,}")
        print(f"   Countries: {recent['Entity'].nunique()}")
        print(f"   Mean GDP per capita: ${recent['GDP_per_capita'].mean():,.2f}")
        
        return df_sorted
    
    def analyze_wdi_gdp(self):
        """Analyze WDI GDP indicators"""
        if self.wdi_data is None:
            print("WDI data not loaded!")
            return
        
        print("\n" + "=" * 80)
        print("WORLD DEVELOPMENT INDICATORS - GDP ANALYSIS")
        print("=" * 80)
        
        # Filter GDP indicators
        gdp_data = self.wdi_data[
            self.wdi_data['Indicator_Code'].str.contains('NY.GDP', na=False) |
            self.wdi_data['Indicator_Name'].str.contains('GDP', case=False, na=False)
        ]
        
        print("\n1. GDP Indicators Overview:")
        print(f"   Total GDP-related records: {len(gdp_data):,}")
        print(f"   Unique indicators: {gdp_data['Indicator_Code'].nunique()}")
        print(f"   Countries: {gdp_data['Country_Name'].nunique()}")
        
        # List indicators
        unique_indicators = gdp_data[['Indicator_Code', 'Indicator_Name']].drop_duplicates()
        print(f"\n2. Available GDP Indicators ({len(unique_indicators)}):")
        for idx, row in unique_indicators.head(15).iterrows():
            print(f"   {row['Indicator_Code']:25s} {row['Indicator_Name'][:50]}")
        if len(unique_indicators) > 15:
            print(f"   ... and {len(unique_indicators) - 15} more indicators")
        
        # Transform to long format for core indicators
        core_codes = [
            'NY.GDP.MKTP.CD',      # GDP (current US$)
            'NY.GDP.MKTP.KD',      # GDP (constant 2015 US$)
            'NY.GDP.PCAP.CD',      # GDP per capita (current US$)
            'NY.GDP.PCAP.KD',      # GDP per capita (constant 2015 US$)
            'NY.GDP.MKTP.KD.ZG',   # GDP growth (annual %)
        ]
        
        core_data = gdp_data[gdp_data['Indicator_Code'].isin(core_codes)]
        
        # Get year columns
        year_cols = [col for col in core_data.columns if col.isdigit()]
        id_cols = ['Country_Name', 'Country_Code', 'Indicator_Name', 'Indicator_Code']
        
        # Melt to long format
        gdp_long = core_data.melt(
            id_vars=id_cols,
            value_vars=year_cols,
            var_name='Year',
            value_name='Value'
        )
        gdp_long['Year'] = gdp_long['Year'].astype(int)
        gdp_long['Value'] = pd.to_numeric(gdp_long['Value'], errors='coerce')
        gdp_long = gdp_long.dropna(subset=['Value'])
        
        print("\n3. Core Indicators Analysis:")
        print(f"   Records (long format): {len(gdp_long):,}")
        print(f"   Year range: {gdp_long['Year'].min()} - {gdp_long['Year'].max()}")
        
        # Analyze each core indicator
        for code in core_codes:
            indicator_data = gdp_long[gdp_long['Indicator_Code'] == code]
            if len(indicator_data) > 0:
                print(f"\n   {code}:")
                print(f"      Records: {len(indicator_data):,}")
                print(f"      Countries: {indicator_data['Country_Name'].nunique()}")
                print(f"      Mean: {indicator_data['Value'].mean():,.2f}")
                print(f"      Median: {indicator_data['Value'].median():,.2f}")
        
        # Latest GDP data
        gdp_current = gdp_long[gdp_long['Indicator_Code'] == 'NY.GDP.MKTP.CD']
        if len(gdp_current) > 0:
            latest_year = gdp_current['Year'].max()
            latest = gdp_current[gdp_current['Year'] == latest_year].sort_values('Value', ascending=False)
            
            print(f"\n4. Top 10 Economies by GDP ({latest_year}):")
            for idx, row in latest.head(10).iterrows():
                print(f"   {row['Country_Name']:30s} ${row['Value']:,.0f}")
        
        return gdp_long
    
    def compare_datasets(self):
        """Compare Maddison and WDI GDP data"""
        if self.maddison_gdp is None or self.wdi_data is None:
            print("Both datasets needed for comparison!")
            return
        
        print("\n" + "=" * 80)
        print("DATASET COMPARISON: MADDISON vs WDI")
        print("=" * 80)
        
        # Get WDI GDP per capita constant
        wdi_gdp_pc = self.wdi_data[self.wdi_data['Indicator_Code'] == 'NY.GDP.PCAP.KD']
        
        print("\n1. Coverage Comparison:")
        print(f"   Maddison GDP:")
        print(f"      Year range: {self.maddison_gdp['Year'].min()} - {self.maddison_gdp['Year'].max()}")
        print(f"      Countries: {self.maddison_gdp['Entity'].nunique()}")
        print(f"      Records: {len(self.maddison_gdp):,}")
        
        print(f"\n   WDI GDP per capita:")
        year_cols = [col for col in wdi_gdp_pc.columns if col.isdigit()]
        non_null_counts = wdi_gdp_pc[year_cols].notna().sum().sum()
        print(f"      Year range: {min(year_cols)} - {max(year_cols)}")
        print(f"      Countries: {wdi_gdp_pc['Country_Name'].nunique()}")
        print(f"      Records (non-null): {non_null_counts:,}")
        
        print("\n2. Data Overlap:")
        # Find common countries and years
        maddison_countries = set(self.maddison_gdp['Code'].unique())
        wdi_countries = set(wdi_gdp_pc['Country_Code'].unique())
        common_countries = maddison_countries & wdi_countries
        print(f"   Common countries: {len(common_countries)}")
        
        # Check overlap for recent years
        recent_years = range(2000, 2024)
        maddison_recent = self.maddison_gdp[self.maddison_gdp['Year'].isin(recent_years)]
        print(f"\n   Maddison (2000-2023): {len(maddison_recent):,} records")
        
        print("\n3. Key Differences:")
        print("   - Maddison focuses on long-run historical data (back to 1950 or earlier)")
        print("   - WDI provides comprehensive recent data with many GDP variants")
        print("   - Maddison emphasizes consistent historical comparisons")
        print("   - WDI includes PPP adjustments and multiple GDP measures")
    
    def generate_summary_report(self, output_file='gdp_analysis_summary.txt'):
        """Generate comprehensive summary report"""
        output_path = OUTPUT_DIR / output_file
        
        print(f"\n\nGenerating summary report: {output_path}")
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("GDP DATA ANALYSIS - COMPREHENSIVE SUMMARY REPORT\n")
            f.write("=" * 80 + "\n\n")
            f.write(f"Generated: {pd.Timestamp.now()}\n\n")
            
            # Maddison summary
            if self.maddison_gdp is not None:
                df = self.maddison_gdp
                f.write("MADDISON GDP PER CAPITA\n")
                f.write("-" * 80 + "\n")
                f.write(f"Records: {len(df):,}\n")
                f.write(f"Countries: {df['Entity'].nunique()}\n")
                f.write(f"Year range: {df['Year'].min()} - {df['Year'].max()}\n")
                f.write(f"Mean GDP per capita: ${df['GDP_per_capita'].mean():,.2f}\n")
                f.write(f"Median GDP per capita: ${df['GDP_per_capita'].median():,.2f}\n\n")
                
                latest_year = df['Year'].max()
                latest = df[df['Year'] == latest_year].sort_values('GDP_per_capita', ascending=False)
                f.write(f"Top 10 Countries ({latest_year}):\n")
                for idx, row in latest.head(10).iterrows():
                    f.write(f"  {row['Entity']:30s} ${row['GDP_per_capita']:,.2f}\n")
                f.write("\n")
            
            # WDI summary
            if self.wdi_data is not None:
                gdp_data = self.wdi_data[
                    self.wdi_data['Indicator_Code'].str.contains('NY.GDP', na=False)
                ]
                f.write("WORLD DEVELOPMENT INDICATORS - GDP\n")
                f.write("-" * 80 + "\n")
                f.write(f"Total GDP indicator records: {len(gdp_data):,}\n")
                f.write(f"Unique indicators: {gdp_data['Indicator_Code'].nunique()}\n")
                f.write(f"Countries: {gdp_data['Country_Name'].nunique()}\n\n")
                
                unique_indicators = gdp_data[['Indicator_Code', 'Indicator_Name']].drop_duplicates()
                f.write("Available Indicators:\n")
                for idx, row in unique_indicators.iterrows():
                    f.write(f"  {row['Indicator_Code']:25s} {row['Indicator_Name']}\n")
            
            f.write("\n" + "=" * 80 + "\n")
            f.write("End of Report\n")
        
        print(f"✓ Summary report saved to: {output_path}")
    
    def create_visualizations(self):
        """Create key visualizations"""
        print("\n\nCreating visualizations...")
        
        # Set style
        sns.set_style('whitegrid')
        plt.rcParams['figure.figsize'] = (14, 8)
        
        # Visualization 1: Maddison GDP trends
        if self.maddison_gdp is not None:
            print("  - Maddison GDP trends...")
            fig, ax = plt.subplots(figsize=(14, 8))
            
            # Select diverse countries
            countries = ['United States', 'China', 'India', 'Germany', 'Japan', 'Brazil']
            for country in countries:
                country_data = self.maddison_gdp[self.maddison_gdp['Entity'] == country]
                if len(country_data) > 0:
                    ax.plot(country_data['Year'], country_data['GDP_per_capita'], 
                           label=country, linewidth=2, marker='o', markersize=3, alpha=0.7)
            
            ax.set_xlabel('Year', fontsize=12)
            ax.set_ylabel('GDP per Capita', fontsize=12)
            ax.set_title('Historical GDP per Capita Trends - Selected Countries', fontsize=14, fontweight='bold')
            ax.legend(fontsize=10)
            ax.grid(True, alpha=0.3)
            
            output_path = OUTPUT_DIR / 'maddison_gdp_trends.png'
            plt.tight_layout()
            plt.savefig(output_path, dpi=150, bbox_inches='tight')
            plt.close()
            print(f"    ✓ Saved: {output_path}")
        
        # Visualization 2: Data coverage heatmap
        if self.maddison_gdp is not None:
            print("  - Data coverage heatmap...")
            fig, ax = plt.subplots(figsize=(16, 10))
            
            # Create pivot table
            top_countries = self.maddison_gdp['Entity'].value_counts().head(30).index
            pivot_data = self.maddison_gdp[self.maddison_gdp['Entity'].isin(top_countries)]
            pivot = pivot_data.pivot_table(
                index='Entity', 
                columns='Year', 
                values='GDP_per_capita',
                aggfunc='count'
            ).fillna(0)
            
            sns.heatmap(pivot, cmap='YlGnBu', cbar_kws={'label': 'Data Available'}, ax=ax)
            ax.set_title('GDP Data Availability (Top 30 Countries by Coverage)', 
                        fontsize=14, fontweight='bold')
            ax.set_xlabel('Year', fontsize=12)
            ax.set_ylabel('Country', fontsize=12)
            
            output_path = OUTPUT_DIR / 'data_coverage_heatmap.png'
            plt.tight_layout()
            plt.savefig(output_path, dpi=150, bbox_inches='tight')
            plt.close()
            print(f"    ✓ Saved: {output_path}")
        
        print("\n✓ Visualizations complete!")


def main():
    """Main execution function"""
    print("\n" + "=" * 80)
    print("GDP DATA COMPREHENSIVE ANALYSIS")
    print("=" * 80 + "\n")
    
    # Initialize analyzer
    analyzer = GDPDataAnalyzer(DATA_DIR)
    
    # Load data
    analyzer.load_data()
    
    # Run analyses
    try:
        analyzer.analyze_maddison_gdp()
    except Exception as e:
        print(f"\nError in Maddison analysis: {e}")
    
    try:
        analyzer.analyze_wdi_gdp()
    except Exception as e:
        print(f"\nError in WDI analysis: {e}")
    
    try:
        analyzer.compare_datasets()
    except Exception as e:
        print(f"\nError in comparison: {e}")
    
    # Generate outputs
    try:
        analyzer.generate_summary_report()
    except Exception as e:
        print(f"\nError generating report: {e}")
    
    try:
        analyzer.create_visualizations()
    except Exception as e:
        print(f"\nError creating visualizations: {e}")
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE!")
    print("=" * 80 + "\n")
    print(f"Output saved to: {OUTPUT_DIR}")
    print("\nGenerated files:")
    print("  - gdp_analysis_summary.txt (text report)")
    print("  - maddison_gdp_trends.png (visualization)")
    print("  - data_coverage_heatmap.png (visualization)")
    print()


if __name__ == "__main__":
    main()
