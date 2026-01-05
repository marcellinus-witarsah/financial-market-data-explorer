import pandas as pd
import yfinance as yf
import plotly.graph_objects as go


def get_candlestick_chart(df, asset_name, currency) -> go.Figure:
    fig = go.Figure(
        data=[
            go.Candlestick(
                x=df.index,
                open=df['Open'],
                high=df['High'],
                low=df['Low'],
                close=df['Close']
            )
        ],
    )
    fig.update_layout(title=f'{asset_name} Candlestick Chart', xaxis_title='Date', yaxis_title=f'Price ({currency})')
    return fig