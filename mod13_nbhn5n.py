from functions.utilFunctions import compareDates, filterDataByDate, parseStockEntryKeys, validateDate
from functions.httpFunctions import makeAlphaVantageRequest
from functions.chartFunctions import generateChart
from models.chart_types import ChartTypes
from models.time_series import TimeSeries
import pygal
import requests
from lxml import etree
import webbrowser
import os
import unittest.mock
from unittest.mock import patch

def get_symbol():
    while True:
        stock = input('\nEnter the stock symbol you are looking for: ').strip().upper()

        if stock.isupper() and stock.isalpha() and 1 <= len(stock) <= 7:
            return stock
        else: 
            print("Invalid stock symbol. Please try again.")

def get_chart():
    while True:
        print('\nChart Types\n--------------\n1. Bar\n2. Line\n')
        chart = input('Enter the chart type you want (1, 2): ').strip()

        if chart == "1":
            chart_type = ChartTypes.BAR
            return chart_type
        elif chart == "2":
            chart_type = ChartTypes.LINE
            return chart_type
        else:
            print("Invalid chart selection. Please enter 1 or 2.")

def get_series():
    while True:
        print('\nSelect the time series of the chart you want to generate\n----------------------------------------------------------\n1. Intraday\n2. Daily\n3. Weekly\n4. Monthly\n')
        series = input('Enter time series option(1, 2, 3, 4): ').strip()

        if len(series) == 1:
            if series == "1":
                time_series=TimeSeries.TIME_SERIES_INTRADAY
                return time_series
            elif series == "2":
                time_series = TimeSeries.TIME_SERIES_DAILY
                return time_series
            elif series == "3":
                time_series = TimeSeries.TIME_SERIES_WEEKLY
                return time_series
            elif series == "4":
                time_series = TimeSeries.TIME_SERIES_MONTHLY
                return time_series
            else:
                print("Invalid time series selection. Please enter 1, 2, 3, or 4.")
        else:
            print("Invalid time series selection. Please enter 1, 2, 3, or 4.")

def get_dates():
    while True:
        start = input('\nEnter start date(YYYY-MM-DD): ').strip()
        end = input('Enter end date(YYYY-MM-DD): ').strip()
        
        if not validateDate(start) or not validateDate(end):
            print("Invalid date format. Please use YYYY-MM-DD.")
            continue

        elif compareDates(start,end) == 1:
            print("Start date must be earlier than end date.")
            continue

        else:
            return [start, end]


def displayPrompts():

    print('Stock Data Visualizer\n---------------------------')

    stock = get_symbol()
    
    chart_type = get_chart()

    time_series = get_series()

    dates = get_dates()
    start = dates[0]
    end = dates[1]

    generateChart(symbol=stock, chart_type=chart_type, time_series=time_series, beginning_date=start, end_date=end)

def main():
    while True:
        displayPrompts()
        choice = input("Would you like to continue viewing stock data? Enter 'y' to continue: ").strip().lower()
        if choice == "y":
            continue
        else:
            print("Thank you and goodbye!")
            break

class TestApp(unittest.TestCase):
    
    @patch('builtins.input', side_effect=['A', 'IBM', "GOOGLE"])
    def test_symbol(self, mock_input):
        result = get_symbol()
        self.assertTrue(result.isupper())
        self.assertTrue(result.isalpha())
        self.assertTrue(1 <= len(result) <= 7)

    @patch('builtins.input', side_effect=['1', '2'])
    def test_chart(self, mock_input):
        result = get_chart()
        self.assertIn(result, [ChartTypes.BAR, ChartTypes.LINE])
    
    @patch('builtins.input', side_effect=['2', '1', '3', '4'])
    def test_series(self, mock_input):
        result = get_series()
        self.assertIn(result, [TimeSeries.TIME_SERIES_INTRADAY, TimeSeries.TIME_SERIES_DAILY, TimeSeries.TIME_SERIES_WEEKLY, TimeSeries.TIME_SERIES_MONTHLY])
    
    @patch('builtins.input', side_effect=['2010-10-10', '2011-10-10'])
    def test_dates(self, mock_input):
        result = get_dates()
        self.assertEqual(len(result), 2)
        self.assertTrue(validateDate(result[0]))
        self.assertTrue(validateDate(result[1]))

if __name__ == '__main__':
    # uncomment to run tests
    unittest.main() 
    # uncomment for main program
    # main()