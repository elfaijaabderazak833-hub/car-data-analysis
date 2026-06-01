import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
from datetime import datetime
df=pd.read_excel('car_sales_data.xlsx')
print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)
#print(df['Company'].unique())
print(df.isnull().sum())
df.columns=df.columns.str.strip().str.lower().str.replace(" ","_")
df['date']=pd.to_datetime(df['date'])
print(df.info())
print(df.columns)
print(df['transmission'].unique())
str_cols=[ 'gender', 'body_style', 'dealer_region', 'company', 'model',
     'transmission', 'color']
for col in str_cols:
    df[col]=df[col].astype('category')
print(df.dtypes)
def outliers(df,col_name):
    Q1=df[col_name].quantile(0.25)
    Q3=df[col_name].quantile(0.75)
    IQR= Q3-Q1
    lower_bound= Q1-1.5*IQR
    upper_bound=Q3+1.5 * IQR
    return lower_bound, upper_bound
lower_annual_income, upper_annual_income=outliers(df,'annual_income')
print(f"louer bound is : {lower_annual_income} upper bound is : {upper_annual_income}")
df['log_annual_income']=np.log(df['annual_income'])
log_lower_annual_income, log_upper_annual_income=outliers(df,'log_annual_income')
print(f"louer bound is : {log_lower_annual_income} upper bound is : {log_upper_annual_income}")

lower_price, upper_price=outliers(df,'price_$')
print(f"louer bound is : {lower_price} upper bound is : {upper_price}")
df['log_price']=np.log(df['price_$'])
log_lower_price,log_upper_price=outliers(df,'log_price')
print(f"louer bound is : {log_lower_price} upper bound is : {log_upper_price}")
plt.figure(figsize=(12,6))
plt.subplot(1,2,1)
plt.boxplot(df['annual_income'], vert=False)
plt.title('Annual Income Before Transformation')
plt.xlabel('Annual Income')
plt.subplot(1,2,2)
plt.boxplot(df['log_annual_income'], vert=False)
plt.title('Annual Income After Transformation')
plt.xlabel('Log Annual Income')
plt.tight_layout()
plt.show()
plt.figure(figsize=(12,6))
plt.subplot(1,2,1)
plt.boxplot(df['price_$'], vert=False)
plt.title('Price Before Transformation')
plt.xlabel('Price')
plt.subplot(1,2,2)
plt.boxplot(df['log_price'], vert=False)
plt.title('Price After Transformation')
plt.xlabel('Log Price')
plt.savefig('IQR.png')
plt.tight_layout()
plt.show()
df['year']=df['date'].dt.year
df['month']=df['date'].dt.month
df['quarter']=df['date'].dt.quarter
bins=[0,10000,25000,50000,100000]
labels=['low', 'medium', 'high', 'premium']
df['price_category']=pd.cut(df['price_$'],bins=bins, labels=labels)
plt.figure(figsize=(12,6))
plt.boxplot([df[df['price_category']== category]['price_$'] for category in labels], labels=labels, patch_artist=True, boxprops=dict(facecolor='skyblue'))
plt.title('Price distribution price category', fontsize=(12), weight='bold')
plt.ylabel('Price')
plt.xlabel('Price Category')
plt.grid(True,linestyle='--',alpha=0.6)
plt.savefig('category.png')
plt.show()
#############
plt.figure(figsize=(12,6))
for category in labels:
    plt.hist(df[df['price_category'] == category]['log_price'], bins=20, alpha=0.6, label=category, edgecolor='black')
plt.title('Log transfomated price', fontsize=12, weight='bold')
plt.xlabel('Log Price', fontsize=16)
plt.ylabel('Frequency', fontsize=12)
plt.legend(title='Price Category', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('log_price.png')
plt.show()

plt.figure(figsize=(8,4))
category_count=df['price_category'].value_counts()
plt.bar(category_count.index, category_count, color='lightcoral', edgecolor='black')
plt.title('Count of Cars by price category', fontsize=16, weight='bold')
plt.xlabel('Price category')
plt.ylabel('Count')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('price_category.png')
plt.show()