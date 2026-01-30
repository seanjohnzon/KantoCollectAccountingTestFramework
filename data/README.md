# Test Data Directory

This directory contains sample data files for testing.

## Files

### sample_stream.xlsx
Sample WhatNot stream sales data for import testing.
Contains columns: Date, Item Name, Quantity, Buyer, Gross Sale Price, Net Earnings, etc.

### sample_marketplace.xlsx
Sample marketplace order data for future testing.

## Usage

These files are used by the test fixtures to populate the test database
with realistic data for regression testing.

## Creating Test Data

To create new test data files:
1. Export a small subset of real data (anonymized if needed)
2. Save as Excel (.xlsx) format
3. Place in this directory
4. Update fixtures in conftest.py if needed
