"""
Visualization utility functions for interactive and static plots
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path


def create_interactive_scatter(df, x, y, color=None, size=None, hover_data=None,
                               title="Interactive Scatter Plot", labels=None):
    """
    Create interactive Plotly scatter plot
    
    Args:
        df: DataFrame with data
        x: Column name for x-axis
        y: Column name for y-axis
        color: Column name for color coding
        size: Column name for marker size
        hover_data: List of columns to show on hover
        title: Plot title
        labels: Dictionary mapping column names to labels
    
    Returns:
        Plotly figure object
    """
    fig = px.scatter(
        df,
        x=x,
        y=y,
        color=color,
        size=size,
        hover_data=hover_data,
        title=title,
        labels=labels or {},
        template='plotly_white',
        height=600
    )
    
    fig.update_traces(marker=dict(line=dict(width=1, color='DarkSlateGrey')))
    fig.update_layout(
        font=dict(size=12),
        title_font=dict(size=16, family='Arial Black'),
        hovermode='closest'
    )
    
    return fig


def create_time_series_plot(df, x='Year', y_cols=None, group_by='ISO3', 
                            title="Time Series", labels=None, countries=None):
    """
    Create interactive time series plot
    
    Args:
        df: DataFrame with time series data
        x: Column name for time axis (usually 'Year')
        y_cols: List of column names to plot
        group_by: Column to group by (usually country)
        title: Plot title
        labels: Dictionary mapping column names to labels
        countries: List of specific countries to plot (None = all)
    
    Returns:
        Plotly figure object
    """
    if countries:
        df = df[df[group_by].isin(countries)]
    
    if y_cols is None:
        # Find numeric columns
        y_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        y_cols = [c for c in y_cols if c != x]
        y_cols = y_cols[:1]  # Just use first one
    
    if len(y_cols) == 1:
        # Single metric
        fig = px.line(
            df,
            x=x,
            y=y_cols[0],
            color=group_by,
            title=title,
            labels=labels or {},
            template='plotly_white',
            height=600
        )
    else:
        # Multiple metrics - create subplots
        fig = make_subplots(
            rows=len(y_cols), cols=1,
            subplot_titles=[f"{labels.get(col, col)}" if labels else col for col in y_cols],
            vertical_spacing=0.1
        )
        
        for i, col in enumerate(y_cols, 1):
            for country in df[group_by].unique():
                country_data = df[df[group_by] == country]
                fig.add_trace(
                    go.Scatter(
                        x=country_data[x],
                        y=country_data[col],
                        name=country,
                        mode='lines',
                        showlegend=(i == 1)
                    ),
                    row=i, col=1
                )
    
    fig.update_layout(
        font=dict(size=11),
        title_font=dict(size=16, family='Arial Black'),
        hovermode='x unified',
        height=150 * len(y_cols) if len(y_cols) > 1 else 600
    )
    
    return fig


def create_correlation_heatmap(df, method='spearman', title="Correlation Matrix", 
                               figsize=(12, 10), save_path=None):
    """
    Create correlation heatmap
    
    Args:
        df: DataFrame with numeric columns
        method: Correlation method ('pearson' or 'spearman')
        title: Plot title
        figsize: Figure size tuple
        save_path: Optional path to save plot
    
    Returns:
        Matplotlib figure
    """
    # Select numeric columns only
    numeric_df = df.select_dtypes(include=[np.number])
    
    # Calculate correlation
    corr = numeric_df.corr(method=method)
    
    # Create heatmap
    fig, ax = plt.subplots(figsize=figsize)
    
    sns.heatmap(
        corr,
        annot=True,
        fmt='.2f',
        cmap='RdBu_r',
        center=0,
        vmin=-1,
        vmax=1,
        square=True,
        linewidths=0.5,
        cbar_kws={'shrink': 0.8, 'label': f'{method.capitalize()} Correlation'},
        ax=ax
    )
    
    ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {save_path}")
    
    return fig


def create_interactive_heatmap(df, x=None, y=None, z=None, title="Heatmap"):
    """
    Create interactive Plotly heatmap
    
    Args:
        df: DataFrame (if x,y,z specified) or correlation matrix
        x: Column for x-axis (optional)
        y: Column for y-axis (optional)
        z: Column for values (optional)
        title: Plot title
    
    Returns:
        Plotly figure object
    """
    if x and y and z:
        # Pivot data for heatmap
        pivot_df = df.pivot(index=y, columns=x, values=z)
    else:
        # Assume df is already a correlation matrix
        pivot_df = df
    
    fig = go.Figure(data=go.Heatmap(
        z=pivot_df.values,
        x=pivot_df.columns,
        y=pivot_df.index,
        colorscale='RdBu_r',
        zmid=0,
        text=pivot_df.values,
        texttemplate='%{text:.2f}',
        textfont={"size": 10},
        colorbar=dict(title="Value")
    ))
    
    fig.update_layout(
        title=title,
        title_font=dict(size=16, family='Arial Black'),
        xaxis_title=x or "X",
        yaxis_title=y or "Y",
        template='plotly_white',
        height=max(400, len(pivot_df) * 30),
        width=max(600, len(pivot_df.columns) * 30)
    )
    
    return fig


def create_bar_chart(df, x, y, color=None, title="Bar Chart", orientation='v', labels=None):
    """
    Create interactive bar chart
    
    Args:
        df: DataFrame
        x: Column for x-axis
        y: Column for y-axis  
        color: Column for color coding
        title: Plot title
        orientation: 'v' for vertical, 'h' for horizontal
        labels: Dictionary mapping column names to labels
    
    Returns:
        Plotly figure object
    """
    fig = px.bar(
        df,
        x=x if orientation == 'v' else y,
        y=y if orientation == 'v' else x,
        color=color,
        title=title,
        labels=labels or {},
        template='plotly_white',
        orientation=orientation,
        height=600
    )
    
    fig.update_layout(
        font=dict(size=12),
        title_font=dict(size=16, family='Arial Black')
    )
    
    return fig


def save_interactive_html(fig, filepath, auto_open=False):
    """
    Save interactive Plotly figure as standalone HTML
    
    Args:
        fig: Plotly figure object
        filepath: Output file path
        auto_open: Whether to open in browser
    """
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    fig.write_html(
        filepath,
        include_plotlyjs='cdn',
        config={
            'displayModeBar': True,
            'displaylogo': False,
            'modeBarButtonsToRemove': ['lasso2d', 'select2d']
        }
    )
    
    size_kb = filepath.stat().st_size / 1024
    print(f"\n✓ Saved interactive visualization: {filepath.name}")
    print(f"  Location: {filepath.parent}")
    print(f"  Size: {size_kb:.1f} KB")
    print(f"  Open in browser: file://{filepath.absolute()}")
    
    if auto_open:
        import webbrowser
        webbrowser.open(f'file://{filepath.absolute()}')


def create_distribution_plot(df, column, bins=30, title=None, color='steelblue'):
    """
    Create distribution plot (histogram + KDE)
    
    Args:
        df: DataFrame
        column: Column name to plot
        bins: Number of histogram bins
        title: Plot title
        color: Plot color
    
    Returns:
        Matplotlib figure
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    data = df[column].dropna()
    
    # Histogram
    ax.hist(data, bins=bins, alpha=0.6, color=color, edgecolor='black', density=True)
    
    # KDE
    from scipy.stats import gaussian_kde
    kde = gaussian_kde(data)
    x_range = np.linspace(data.min(), data.max(), 200)
    ax.plot(x_range, kde(x_range), 'r-', linewidth=2, label='KDE')
    
    # Statistics
    mean_val = data.mean()
    median_val = data.median()
    ax.axvline(mean_val, color='green', linestyle='--', linewidth=2, label=f'Mean: {mean_val:.2f}')
    ax.axvline(median_val, color='orange', linestyle='--', linewidth=2, label=f'Median: {median_val:.2f}')
    
    ax.set_xlabel(column, fontsize=12)
    ax.set_ylabel('Density', fontsize=12)
    ax.set_title(title or f'Distribution of {column}', fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    return fig


def create_comparison_plot(df, groups_col, value_col, title="Group Comparison"):
    """
    Create box plot for comparing groups
    
    Args:
        df: DataFrame
        groups_col: Column containing group labels
        value_col: Column containing values to compare
        title: Plot title
    
    Returns:
        Plotly figure object
    """
    fig = px.box(
        df,
        x=groups_col,
        y=value_col,
        title=title,
        template='plotly_white',
        height=600,
        points='outliers'
    )
    
    fig.update_layout(
        font=dict(size=12),
        title_font=dict(size=16, family='Arial Black'),
        xaxis_title=groups_col,
        yaxis_title=value_col
    )
    
    return fig
