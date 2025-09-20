import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress



def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']
    plt.scatter(x, y)

    # Create first line of best fit
    first_result = linregress(x, y, alternative = 'two-sided', nan_policy = 'omit')
    years_up_to_2050 = range(1880, 2051)
    plt.plot(years_up_to_2050, first_result.slope * years_up_to_2050 + first_result.intercept)
    plt.show()

    # Create second line of best fit
    recent_df = df[df['Year'] >= 2000]
    x_recent = recent_df['Year']
    y_recent = recent_df['CSIRO Adjusted Sea Level']


    second_result = linregress(x_recent, y_recent, alternative = 'two-sided', nan_policy = 'omit')
    years_2000_to_2050 = range(2000, 2051)
    plt.plot(years_2000_to_2050, second_result.slope * years_2000_to_2050 + second_result.intercept)
    plt.show()

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()


draw_plot()