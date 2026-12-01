# Project Roadmap

## Design, User Interface, and Customization
- [ ] Set up a modular Python application structure
- [ ] Separate data processing, population modeling, interface, and visualization components
- [ ] Set up a checklist where users can select different demographic indicators 
- [ ] Create a dashboard style interface to display the selected demographic indicators with both graphs and numeric stats
- [ ] Work on layout and navigation
- [ ] Store data using CSV files
- [ ] Display total population data for the given date range on a continuous line graph
- [ ] Add an interactive slider that lets users select the year on the line graph
- [ ] Add historical data, future projections, and a custom simulation option
- [ ] Add country and geographic region selection menus
- [ ] Create a menu that lets users pick different population projection sources
- [ ] Allow users to select the starting and ending year
- [ ] Add controls for selecting different statistic and comparison options
- [ ] Allow users to reset simulation parameters

## Data Collection and Processing
- [ ] Obtain historical population data from 1950 onward for the 37 countries I selected
- [ ] Obtain population projections through 2100 from different organizations
- [ ] Collect annual birth rates, death rates, and net migration statistics
- [ ] Collect and organize available ethnic composition and migration-background data
- [ ] Import and process datasets using pandas
- [ ] Standardize column names, country names, units, and data types

## Population Model Development
- [ ] Develop functions for filtering datasets by country, year, and projection source
- [ ] Implement the demographic balancing equation
- [ ] Add loops to calculate population changes for each consecutive year
- [ ] Develop functions for modifying birth rates, death rates, and net migration
- [ ] Calculate annual growth rates and cumulative population changes

## Data Visualization
- [ ] Use Matplotlib to generate population trend graphs
- [ ] Add population pyramids for displaying age distributions
- [ ] Create stacked charts or pie charts for ethnic composition and migration backgrounds
- [ ] Add an option to see ethnic or migration data on a continuous line chart for a given date range, with an adjustable slider
- [ ] Add graphical comparisons between countries, projection sources, and custom scenarios

## Testing and Refinement
- [ ] Test population calculations against known values
- [ ] Verify that dataset retrieval and filtering are accurate
- [ ] Develop mechanisms for input validation and exception handling
- [ ] Make sure unavailable or incomplete datasets 
- [ ] Test interface functionality and usability
- [ ] Document modeling assumptions and data limitations


