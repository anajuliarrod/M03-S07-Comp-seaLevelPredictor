import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress



def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']
    plt.scatter(x, y) # ana's comment: plotting the scatter 

    # Create first line of best fit
    # ana's comment: for the first result, I used the linregress as asked to generate the slope
    # ana's comment: for the parameters, there's x and y, but there's also:
    # ana's comment: alternative = 'two-sided' that indicates that the slope differs from 0
    # ana's comment: nan-policy = 'omit' to ignore missing values
    first_result = linregress(x, y, alternative = 'two-sided', nan_policy = 'omit')
    # ana's comment: the range excludes the last digit, so I considered 2051
    years_up_to_2050 = range(1880, 2051)
    # ana's comment: plotting a linear function like y = ax +b
    # ana's comment: years_up_to_2050 = x; first_result.slope = a; first_result.intercept = b
    plt.plot(years_up_to_2050, first_result.slope * years_up_to_2050 + first_result.intercept)

    # Create second line of best fit
    # ana's comment: filtering the recent data - from 2000 to now
    recent_df = df[df['Year'] >= 2000]
    x_recent = recent_df['Year']
    y_recent = recent_df['CSIRO Adjusted Sea Level']

    # ana's comment: doing the same as the first result, but with the recent data variables
    second_result = linregress(x_recent, y_recent, alternative = 'two-sided', nan_policy = 'omit')
    years_2000_to_2050 = range(2000, 2051)
    plt.plot(years_2000_to_2050, second_result.slope * years_2000_to_2050 + second_result.intercept)

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()


# ana's comment: I have trouble running the files, so I added this idiom that checks if the script is being run directly
if __name__ == '__main__':
    draw_plot() # ana's comment: just calling the function
    plt.close()  # ana's comment: close the figure to save memory