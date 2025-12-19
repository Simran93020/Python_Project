
import pandas as pd
import numpy as np
import matplotlib.pyplot as pit      #used for visualisation
import seaborn as sns
from numpy.testing.print_coercion_tables import print_coercion_table

df = pd.read_csv(
    r"C:\Users\Lenovo\Desktop\Python_Diwali_Sales_Analysis\Python_Diwali_Sales_Analysis\Diwali Sales Data.csv",
    encoding='ISO-8859-1'
)

print(df)

print(df.shape)    # Check number of rows and columns
print(df.columns)  # Check column names
print(df.info())

df.drop(["Status","unnamed1"], axis=1,inplace=True)

''' df.drop =dropping from Dataframe,
    ()start of instruction
    [] inside this write col name
    axis=1 means vertical row
    "inplace" is used to save the changes made 
'''
print(df.info())
# #df.info()  check the table with its data types
#
print(pd.isnull(df).sum())
# #pd.isnull = checks for null values in data using pandas as pd
# #.sum return total of null values in data
#
print(df.shape)
# #retruns total number of entries in table horizontally and vertically
#
df.dropna(inplace=True)
print(df.shape) #checking the shape(count) of table after dropping null values
#
print(df['Amount'])
#
df['Amount'] =df['Amount'].astype('int')
#.astype is used to change the data type of current table
print(df.info())
#
print(df.describe())
#this gives statistical summary for all numeric columns in data
#command from pandas

print(df[['Age', 'Orders', 'Amount']].describe())
#use double square brackets while writing col. Names

'''EXPLORATORY DATA ANALYSIS  (EDA)'''

print(sns.countplot(x = 'Gender',data = df))
#sns = library
#countplot = count the data
#x = place the data on 'x axis' i,e. gender
#data =df i.e, from data df

ax = sns.countplot(x ='Gender',data = df)
for bars in ax.containers:      #add labels in chart
    ax.bar_label(bars)
print(ax)

sales_gen = df.groupby(['Gender'], as_index=False)['Amount'].sum().sort_values(by='Amount', ascending=False)

print(
     sns.barplot(x= 'Gender', y= 'Amount', data = sales_gen)
      )
#using barplot to analyze sales among men and women

print(df.columns)

'''AGE GROUP'''

print(sns.countplot(data = df, x = 'Age Group'))  ##without HUE
#Hue = Add colour differentiation based group eg gender = male, female

ax= sns.countplot(data = df, x = 'Age Group', hue = 'Gender')
for bars in ax.containers:
    ax.bar_label(bars)
print(ax)

#Total Amount VS Age Group
sale_age = df.groupby(['Age Group'], as_index=False)['Amount'].sum().sort_values(by='Amount',ascending=False)
sns.barplot(x= 'Age Group', y= 'Amount', data = sale_age)
print(sale_age)


'''STATE'''

#Total NO. of orders from top 10 States
sales_state = df.groupby(['State'], as_index=False)['Orders'].sum().sort_values(by='Orders',ascending=False).head(10)
sns.set(rc={'figure.figsize':(15,5)}) #set figure size
sns.barplot(data = sales_state, x= 'State', y= 'Orders') #create bar plot
print(sales_state)

#total sales by amount top 10 States
sales_state = df.groupby(['State'], as_index=False)['Amount'].sum().sort_values(by='Amount',ascending=False).head(10)
sns.set(rc={'figure.figsize':(15,5)}) #set figure size
sns.barplot(data = sales_state, x= 'State', y= 'Amount') #create bar plot
print(sales_state)

'''MARITAL STATUS'''
#counting on basis of marital status
ax = sns.countplot(data = df, x = 'Marital_Status')
sns.set(rc={'figure.figsize':(7,5)})
for bars in ax.containers:
    ax.bar_label(bars)
print(ax)

#RESULT: Marital People are more into shopping

#by Amount(pricing/Money)
sales_state = (df.groupby(['Marital_Status', 'Gender'],
                         as_index=False)
                            ['Amount'].sum().sort_values(by='Amount',ascending=False))

sns.set(rc={'figure.figsize':(6,5)})
sns.barplot(data = sales_state, x = 'Marital_Status', y= 'Amount', hue= 'Gender')
print(sales_state)

'''occupation'''

sns.set(rc={'figure.figsize':(20,25)})
ax = sns.countplot(data  = df, x = 'Occupation')
for bars in ax.containers:
    ax.bar_label(bars)
print(ax)


sales_state = df.groupby(['Occupation'], as_index=False)['Amount'].sum().sort_values(by='Amount',ascending=False)
sns.set(rc={'figure.figsize':(20,5)})
sns.barplot(data = sales_state, x = 'Occupation', y = 'Amount')

##From the above graph we see that most of the buyers are from 1. IT, 2. Aviation, 3. Healthcare

'''Product Category'''
#on the basis of Number of orders
sns.set(rc={'figure.figsize':(20,5)})
ax = sns.countplot(data = df, x = 'Product_Category')
for bars in ax.containers:
    ax.bar_label(bars)
print(ax)

#RESULT : it is clear most of the highest ordered products are from 1 Clothing, 2.Food, 3.Electronics

#on the basis of Amount spent(total price)
sales_state = df.groupby(['Product_Category'], as_index=False)['Amount'].sum().sort_values(by='Amount',ascending=False)
sns.set(rc={'figure.figsize':(20,25)})
sns.barplot(data= sales_state,x = 'Product_Category',y='Amount')

#Result: It is Clear that most amount spent is on 1.Food 2.Clothing 3.Electronics & Footwear

#on the BASIS of PRODUCT ID
sales_state = df.groupby(['Product_ID'], as_index=False)['Orders'].sum().sort_values(by='Orders',ascending=False).head(10)
sns.set(rc={'figure.figsize':(20,5)})
sns.barplot(data = sales_state, x = 'Product_ID', y= 'Orders')

#top 10most sold Product(Same as above)

fig1, ax1 = pit.subplots(figsize=(12, 7))

df.groupby('Product_ID')['Orders'] \
  .sum() \
  .nlargest(10) \
  .sort_values(ascending=False) \
  .plot(kind='bar', ax=ax1)





