import io
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

st.set_page_config(page_title='InsightIQ | Business Intelligence', page_icon='📊', layout='wide')
st.title('📊 InsightIQ')
st.caption('Business Intelligence & Sales Analytics | Nitish Raj | ReadyNest Corp')
page = st.sidebar.radio('Navigation', ['Overview','Data Quality','Sales Analytics','Profitability','Customer Analytics','Reports'])
upload = st.sidebar.file_uploader('Upload Superstore-compatible CSV', type='csv')
required = ['Order ID','Order Date','Ship Date','Customer ID','Product ID','Category','Region','Segment','Sales','Profit','Quantity','Discount']
if upload is None:
    st.info('Upload a sales CSV to begin. Monetary values use the source dataset units.')
    st.write('Required columns:', ', '.join(required))
    st.stop()
try:
    try: raw = pd.read_csv(io.BytesIO(upload.getvalue()), encoding='utf-8-sig')
    except UnicodeDecodeError: raw = pd.read_csv(io.BytesIO(upload.getvalue()), encoding='latin1')
except Exception as e:
    st.error(f'Unable to read CSV: {e}'); st.stop()
raw.columns = raw.columns.str.strip()
missing = [c for c in required if c not in raw.columns]
if missing:
    st.error('Missing required columns: '+', '.join(missing)); st.stop()
if raw.empty:
    st.warning('The dataset is empty.'); st.stop()
df = raw.copy()
for c in ['Sales','Profit','Quantity','Discount']:
    df[c] = pd.to_numeric(df[c], errors='coerce').replace([np.inf,-np.inf],np.nan)
for c in ['Order Date','Ship Date']:
    df[c] = pd.to_datetime(df[c], format='%m/%d/%Y', errors='coerce').fillna(pd.to_datetime(df[c],format='%Y-%m-%d',errors='coerce'))
invalid = df[required].isna().any(axis=1) | (df['Sales']<0) | (df['Quantity']<=0) | (df['Quantity']%1!=0) | ~df['Discount'].between(0,1) | (df['Ship Date']<df['Order Date'])
exact = raw.duplicated()
subset = [c for c in raw.columns if c!='Row ID']
potential = raw.duplicated(subset=subset,keep=False) & ~raw.duplicated(keep=False)
quality = pd.DataFrame({'Check':['Missing cells','Exact duplicate rows (extra copies)','Potential duplicate rows (excluding Row ID)','Invalid order dates','Invalid ship dates','Ship date before order date','Negative sales','Invalid quantities','Invalid discounts','Invalid numeric cells','Rows excluded from analytics'], 'Count':[int(raw.isna().sum().sum()),int(exact.sum()),int(potential.sum()),int(df['Order Date'].isna().sum()),int(df['Ship Date'].isna().sum()),int((df['Ship Date']<df['Order Date']).sum()),int((df['Sales']<0).sum()),int((df['Quantity'].isna()|(df['Quantity']<=0)|(df['Quantity']%1!=0)).sum()),int((~df['Discount'].between(0,1)).sum()),int(df[['Sales','Profit','Quantity','Discount']].isna().sum().sum()),int((invalid|exact).sum())]})
df = df.loc[~(invalid|exact)].copy()
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.to_period('M').dt.to_timestamp()
df['Discount Group'] = pd.cut(df['Discount'],[-.01,0,.1,.2,.4,1],labels=['No Discount','Low Discount','Moderate Discount','High Discount','Very High Discount'])
df['Profit Status'] = np.select([df.Profit>0,df.Profit<0],['Profitable','Loss-Making'],default='Break-Even')
st.sidebar.header('Filters')
for c in ['Year','Region','Category','Segment']:
    options = sorted(df[c].unique().tolist())
    selected = st.sidebar.multiselect(c,options,default=options)
    df = df[df[c].isin(selected)]
st.caption(f'Raw records: {len(raw):,} | Filtered valid records: {len(df):,} | Currency: source units')
def download(data,name):
    st.download_button('Download '+name, data.to_csv(index=False).encode('utf-8-sig'),name+'.csv','text/csv',key=name)
if page=='Data Quality':
    st.header('Data Quality | Entire uploaded dataset')
    st.dataframe(quality,hide_index=True,use_container_width=True)
    st.caption('Invalid rows and extra exact duplicates are excluded from analytics. Potential duplicates are retained unless independently invalid.')
    st.dataframe(pd.DataFrame({'Column':raw.columns,'Type':raw.dtypes.astype(str).values,'Missing':raw.isna().sum().values}),hide_index=True)
    download(quality,'data_quality_report')
    st.stop()
if df.empty:
    st.warning('No valid records match the current filters.'); st.stop()
def ratio(a,b): return a/b if b else np.nan
def fmt(x): return f'{x:,.2f}' if pd.notna(x) else 'N/A'
def pct(x): return f'{x:.2%}' if pd.notna(x) else 'N/A'
sales,profit=df.Sales.sum(),df.Profit.sum()
orders,customers=df['Order ID'].nunique(),df['Customer ID'].nunique()
kpis={'Revenue':fmt(sales),'Profit':fmt(profit),'Orders':f'{orders:,}','Customers':f'{customers:,}','Products':f"{df['Product ID'].nunique():,}",'Units Sold':f'{df.Quantity.sum():,.0f}','Profit Margin':pct(ratio(profit,sales)),'Average Order Value':fmt(ratio(sales,orders)),'Revenue per Customer':fmt(ratio(sales,customers)),'Average Discount':pct(df.Discount.mean()),'Loss-Making Records':f'{(df.Profit<0).sum():,}','Loss Record Rate':pct((df.Profit<0).mean())}
def summary(c):
    a=df.groupby(c,observed=True).agg(Sales=('Sales','sum'),Profit=('Profit','sum'),Orders=('Order ID','nunique'),Customers=('Customer ID','nunique'),Records=('Sales','size')).reset_index()
    a['Margin %']=100*a.Profit/a.Sales.replace(0,np.nan)
    return a
def chart(c,y='Sales'):
    a=summary(c)
    if c=='Month': fig=px.line(a,x=c,y=y,markers=True,title=f'Monthly {y}')
    else: fig=px.bar(a,x=c,y=y,color=y,color_continuous_scale='Teal' if y=='Sales' else 'RdYlGn',title=f'{y} by {c}')
    st.plotly_chart(fig,use_container_width=True)
st.header(page)
if page=='Overview':
    for i in range(0,len(kpis),4):
        for col,(k,v) in zip(st.columns(4),list(kpis.items())[i:i+4]): col.metric(k,v)
    chart('Month'); a,b=st.columns(2)
    with a: chart('Category')
    with b: chart('Region')
    with st.expander('Dataset preview (identifiers hidden)'):
        st.dataframe(df[['Order Date','Category','Region','Segment','Sales','Profit','Quantity','Discount']].head(10))
elif page=='Sales Analytics':
    for c in ['Month','Category','Region','Segment']:
        chart(c); st.dataframe(summary(c),hide_index=True)
elif page=='Profitability':
    st.metric('Profit Margin',kpis['Profit Margin']); st.metric('Loss-Making Records',kpis['Loss-Making Records'])
    chart('Category','Profit'); chart('Discount Group','Profit')
    st.plotly_chart(px.pie(summary('Profit Status'),names='Profit Status',values='Records',hole=.45,title='Profit status distribution'),use_container_width=True)
    st.dataframe(summary('Discount Group'),hide_index=True)
    st.caption('Discount findings are associations, not proof of causation.')
elif page=='Customer Analytics':
    st.metric('Unique Customers',kpis['Customers']); st.metric('Average Order Value',kpis['Average Order Value']); st.metric('Revenue per Customer',kpis['Revenue per Customer'])
    chart('Segment'); chart('Segment','Profit'); st.dataframe(summary('Segment'),hide_index=True)
elif page=='Reports':
    download(pd.DataFrame(list(kpis.items()),columns=['KPI','Value']),'kpi_summary')
    for c in ['Month','Category','Region','Segment','Discount Group','Profit Status']:
        download(summary(c),c.lower().replace(' ','_')+'_analysis')
    download(quality,'data_quality_report')
st.divider(); st.caption('InsightIQ | Week 1 analytics prototype | Historical descriptive analysis')
