import streamlit as st
import pandas as pd
import plotly.express as px
import requests
from datetime import datetime

st.set_page_config(page_title="Global Development Insights", page_icon="🌍", layout="wide")

FOREST = "#176B45"
DEEP_GREEN = "#0D4F36"
MID_GREEN = "#2E8B62"
MINT = "#75C9A3"
PALE_GREEN = "#F2F9F5"
GRID_COLOR = "#DCEAE2"
TEXT = "#173D30"
MUTED = "#587065"
COLOR_SEQUENCE = ["#176B45", "#75C9A3", "#2E8B62", "#A8DCC2", "#0D4F36", "#4EAA7D", "#CFEBDD", "#6B8F7D"]

st.markdown("""
<style>
.stApp{background:linear-gradient(180deg,#FFFFFF 0%,#F2F9F5 100%)}
.block-container{padding-top:.8rem;padding-bottom:2rem;max-width:1780px}
h1,h2,h3{color:#173D30}
.dashboard-header{height:122px;padding:0 34px;border-radius:16px;color:#fff;margin-bottom:14px;
 background:linear-gradient(108deg,#0D4F36 0%,#176B45 52%,#2E8B62 100%);
 box-shadow:0 10px 24px rgba(13,79,54,.18);display:grid;grid-template-columns:minmax(0,1fr) 1px auto;
 align-items:center;column-gap:24px}
.header-copy{display:flex;flex-direction:column;justify-content:center;gap:4px}
.dashboard-header h1{color:#fff;margin:0!important;padding:0!important;font-size:2rem;line-height:1.04;font-weight:800}
.dashboard-header p{color:#EAF7F0;margin:0!important;padding:0!important;font-size:1.05rem}
.header-divider{width:1px;height:58px;background:rgba(255,255,255,.78)}
.header-credit{height:76px;display:flex;align-items:center;color:#fff;font-size:.92rem;white-space:nowrap}
.filter-panel{background:#fff;border:1px solid #CFE3D7;border-radius:14px;padding:14px 18px 8px;
 box-shadow:0 5px 16px rgba(13,79,54,.07);margin:0 0 15px}
.filter-title{font-size:.82rem;text-transform:uppercase;letter-spacing:.08em;font-weight:800;color:#176B45;margin-bottom:2px}
.filter-note{font-size:.84rem;color:#587065;margin-bottom:6px}
div[data-testid="stMetric"]{background:#fff;border:1px solid #CFE3D7;border-top:4px solid #176B45;
 padding:12px 16px;border-radius:13px;box-shadow:0 5px 14px rgba(13,79,54,.08);min-height:120px}
div[data-testid="stMetricLabel"]{color:#587065;font-weight:650;font-size:.84rem}
div[data-testid="stMetricValue"]{color:#173D30;font-weight:800;font-size:1.8rem}
div[data-testid="stPlotlyChart"]{background:#fff;border:1px solid #CFE3D7;border-radius:14px;padding:7px;
 overflow:hidden;box-shadow:0 5px 16px rgba(13,79,54,.06)}
.section-title{font-size:1.2rem;font-weight:800;color:#173D30;margin:13px 0 8px}
div[data-testid="stExpander"]{background:#fff;border:1px solid #CFE3D7;border-radius:12px}
/* Top filter controls */
div[data-testid="stSelectbox"]>div>div,div[data-testid="stMultiSelect"]>div>div{border-color:#A9CDB8;border-radius:9px}
div[data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"]{background:#176B45}
.filter-panel + div div[data-testid="stButton"] button,div[data-testid="stButton"] button{border-radius:9px}
@media(max-width:900px){.dashboard-header{height:auto;min-height:120px;padding:18px 22px;grid-template-columns:1fr}.dashboard-header h1{font-size:1.55rem}.header-divider,.header-credit{display:none}.block-container{padding-top:.5rem}div[data-testid="stMetricValue"]{font-size:1.45rem}}
@media print{@page{size:A4 landscape;margin:10mm}header[data-testid="stHeader"],div[data-testid="stToolbar"],div[data-testid="stDecoration"],div[data-testid="stStatusWidget"],.stDeployButton{display:none!important}.block-container{max-width:none!important;padding:0!important}.dashboard-header,div[data-testid="stMetric"],div[data-testid="stPlotlyChart"]{box-shadow:none!important;break-inside:avoid}}
</style>
""",unsafe_allow_html=True)

# Final header sizing/alignment override
st.markdown("""
<style>
.dashboard-header{
    height:154px !important;
    min-height:154px !important;
    padding:0 40px !important;
    display:grid !important;
    grid-template-columns:minmax(0,1fr) 1px auto !important;
    align-items:center !important;
    column-gap:28px !important;
}
.header-copy{
    height:92px !important;
    display:flex !important;
    flex-direction:column !important;
    justify-content:center !important;
    align-items:flex-start !important;
    gap:5px !important;
}
.dashboard-header h1{margin:0 !important;padding:0 !important;line-height:1.06 !important;}
.dashboard-header p{margin:0 !important;padding:0 !important;line-height:1.12 !important;}
.header-divider{height:66px !important;align-self:center !important;}
.header-credit{height:92px !important;display:flex !important;align-items:center !important;margin:0 !important;padding:0 !important;}
@media(max-width:900px){
    .dashboard-header{height:auto !important;min-height:134px !important;padding:20px 24px !important;grid-template-columns:1fr !important;}
    .header-copy{height:auto !important;min-height:88px !important;justify-content:center !important;}
    .header-divider,.header-credit{display:none !important;}
}
</style>
""",unsafe_allow_html=True)

COUNTRIES = {
    "Albania":"ALB","Austria":"AUT","Belgium":"BEL","Bosnia and Herzegovina":"BIH",
    "Bulgaria":"BGR","Croatia":"HRV","Cyprus":"CYP","Czechia":"CZE","Denmark":"DNK",
    "Estonia":"EST","Finland":"FIN","France":"FRA","Germany":"DEU","Greece":"GRC",
    "Hungary":"HUN","Iceland":"ISL","Ireland":"IRL","Italy":"ITA","Latvia":"LVA",
    "Lithuania":"LTU","Luxembourg":"LUX","Malta":"MLT","Montenegro":"MNE",
    "Netherlands":"NLD","North Macedonia":"MKD","Norway":"NOR","Poland":"POL",
    "Portugal":"PRT","Romania":"ROU","Serbia":"SRB","Slovak Republic":"SVK",
    "Slovenia":"SVN","Spain":"ESP","Sweden":"SWE","Switzerland":"CHE",
    "Türkiye":"TUR","Ukraine":"UKR","United Kingdom":"GBR"
}
CAPITALS = {
    "ALB":(41.3275,19.8187,"Tirana"),"AUT":(48.2082,16.3738,"Vienna"),"BEL":(50.8503,4.3517,"Brussels"),
    "BIH":(43.8563,18.4131,"Sarajevo"),"BGR":(42.6977,23.3219,"Sofia"),"HRV":(45.8150,15.9819,"Zagreb"),
    "CYP":(35.1856,33.3823,"Nicosia"),"CZE":(50.0755,14.4378,"Prague"),"DNK":(55.6761,12.5683,"Copenhagen"),
    "EST":(59.4370,24.7536,"Tallinn"),"FIN":(60.1699,24.9384,"Helsinki"),"FRA":(48.8566,2.3522,"Paris"),
    "DEU":(52.5200,13.4050,"Berlin"),"GRC":(37.9838,23.7275,"Athens"),"HUN":(47.4979,19.0402,"Budapest"),
    "ISL":(64.1466,-21.9426,"Reykjavik"),"IRL":(53.3498,-6.2603,"Dublin"),"ITA":(41.9028,12.4964,"Rome"),
    "LVA":(56.9496,24.1052,"Riga"),"LTU":(54.6872,25.2797,"Vilnius"),"LUX":(49.6116,6.1319,"Luxembourg"),
    "MLT":(35.8989,14.5146,"Valletta"),"MNE":(42.4304,19.2594,"Podgorica"),"NLD":(52.3676,4.9041,"Amsterdam"),
    "MKD":(41.9981,21.4254,"Skopje"),"NOR":(59.9139,10.7522,"Oslo"),"POL":(52.2297,21.0122,"Warsaw"),
    "PRT":(38.7223,-9.1393,"Lisbon"),"ROU":(44.4268,26.1025,"Bucharest"),"SRB":(44.7866,20.4489,"Belgrade"),
    "SVK":(48.1486,17.1077,"Bratislava"),"SVN":(46.0569,14.5058,"Ljubljana"),"ESP":(40.4168,-3.7038,"Madrid"),
    "SWE":(59.3293,18.0686,"Stockholm"),"CHE":(46.9480,7.4474,"Bern"),"TUR":(39.9334,32.8597,"Ankara"),
    "UKR":(50.4501,30.5234,"Kyiv"),"GBR":(51.5074,-0.1278,"London")
}
INDICATORS = {
    "GDP":{"code":"NY.GDP.MKTP.CD","unit":"currency","description":"Gross domestic product in current US dollars"},
    "GDP per capita":{"code":"NY.GDP.PCAP.CD","unit":"currency","description":"GDP divided by the country's population"},
    "GDP growth":{"code":"NY.GDP.MKTP.KD.ZG","unit":"percentage","description":"Annual percentage growth of GDP"},
    "Population":{"code":"SP.POP.TOTL","unit":"number","description":"Total population"},
    "Unemployment":{"code":"SL.UEM.TOTL.ZS","unit":"percentage","description":"Unemployment as a percentage of the labour force"},
    "Inflation":{"code":"FP.CPI.TOTL.ZG","unit":"percentage","description":"Annual percentage change in consumer prices"},
    "Life expectancy":{"code":"SP.DYN.LE00.IN","unit":"years","description":"Life expectancy at birth"},
    "Internet users":{"code":"IT.NET.USER.ZS","unit":"percentage","description":"Individuals using the internet as a percentage of population"},
    "Urban population":{"code":"SP.URB.TOTL.IN.ZS","unit":"percentage","description":"Urban population as a percentage of total population"},
    "CO₂ emissions per capita":{"code":"EN.ATM.CO2E.PC","unit":"decimal","description":"Carbon dioxide emissions in metric tons per person"},
}

def format_value(value, unit):
    if pd.isna(value): return "No data"
    if unit == "currency":
        if abs(value) >= 1e12: return f"${value/1e12:,.2f}T"
        if abs(value) >= 1e9: return f"${value/1e9:,.2f}B"
        if abs(value) >= 1e6: return f"${value/1e6:,.2f}M"
        return f"${value:,.0f}"
    if unit == "percentage": return f"{value:,.1f}%"
    if unit == "years": return f"{value:,.1f} years"
    if unit == "number":
        if abs(value) >= 1e9: return f"{value/1e9:,.2f}B"
        if abs(value) >= 1e6: return f"{value/1e6:,.2f}M"
        if abs(value) >= 1e3: return f"{value/1e3:,.1f}K"
        return f"{value:,.0f}"
    return f"{value:,.2f}"

def axis_format(unit):
    if unit == "currency": return {"tickprefix":"$","tickformat":"~s"}
    if unit == "percentage": return {"ticksuffix":"%","tickformat":",.1f"}
    if unit == "years": return {"ticksuffix":" years","tickformat":",.1f"}
    if unit == "number": return {"tickformat":"~s"}
    return {"tickformat":",.2f"}

def style_chart(fig, title, height=420, legend=False):
    fig.update_layout(
        title=dict(text=title,x=.02,y=.96,xanchor="left",yanchor="top",font=dict(size=18,color=TEXT)),
        height=height,margin=dict(l=18,r=18,t=108 if legend else 80,b=25),plot_bgcolor="white",
        paper_bgcolor="rgba(0,0,0,0)",font=dict(color="#365B6D"),hoverlabel=dict(bgcolor="white",font_size=13)
    )
    if legend:
        fig.update_layout(legend=dict(orientation="h",x=.02,xanchor="left",y=1.02,yanchor="bottom",title_text="",font=dict(size=12)))
    return fig

@st.cache_data(ttl=3600, show_spinner=False)
def get_world_bank_data(country_codes, indicator_code, start_year, end_year):
    url = f"https://api.worldbank.org/v2/country/{';'.join(country_codes)}/indicator/{indicator_code}"
    params = {"format":"json","date":f"{start_year}:{end_year}","per_page":20000}
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        response_data = response.json()
    except requests.exceptions.Timeout as e:
        raise RuntimeError("The World Bank API took too long to respond. Please try again.") from e
    except requests.exceptions.ConnectionError as e:
        raise RuntimeError("The application could not connect to the World Bank API.") from e
    except requests.exceptions.HTTPError as e:
        raise RuntimeError(f"The World Bank API returned an HTTP error: {e}") from e
    except ValueError as e:
        raise RuntimeError("The World Bank API returned an invalid response.") from e
    if not isinstance(response_data, list) or len(response_data) < 2 or response_data[1] is None:
        return pd.DataFrame()
    records = []
    for item in response_data[1]:
        country_information = item.get("country", {})
        records.append({
            "Country": country_information.get("value"),
            "Country_Code": item.get("countryiso3code"),
            "Year": item.get("date"),
            "Value": item.get("value"),
            "Indicator": item.get("indicator", {}).get("value"),
        })
    data = pd.DataFrame(records)
    if data.empty: return data
    data["Year"] = pd.to_numeric(data["Year"], errors="coerce")
    data["Value"] = pd.to_numeric(data["Value"], errors="coerce")
    data = data.dropna(subset=["Year","Value"])
    data["Year"] = data["Year"].astype(int)
    return data.sort_values(["Country","Year"])

st.markdown("""<div class="dashboard-header"><div class="header-copy"><h1>European Development Indicators</h1><p>Compare development indicators across Europe using the World Bank Indicators API</p></div><div class="header-divider"></div><div class="header-credit">Created by Yasin Navid</div></div>""",unsafe_allow_html=True)
current_year=datetime.now().year
DEFAULT_COUNTRIES=["Greece","Germany","France","Italy","Spain"]
def reset_filters():
    st.session_state["selected_countries"]=DEFAULT_COUNTRIES
    st.session_state["selected_indicator"]="GDP per capita"
    st.session_state["selected_years"]=(2000,current_year)

st.markdown('<div class="filter-panel"><div class="filter-title">Dashboard filters</div><div class="filter-note">Select up to 10 European countries, one indicator and a year range.</div></div>',unsafe_allow_html=True)
f1,f2,f3,f4=st.columns([2.4,1.8,2.2,.9],vertical_alignment="bottom")
with f1:
    selected_countries=st.multiselect("European countries",list(COUNTRIES.keys()),default=DEFAULT_COUNTRIES,key="selected_countries",placeholder="Select countries")
with f2:
    selected_indicator=st.selectbox("Development indicator",list(INDICATORS.keys()),index=list(INDICATORS.keys()).index("GDP per capita"),key="selected_indicator")
with f3:
    selected_years=st.slider("Year range",min_value=1990,max_value=current_year,value=(2000,current_year),step=1,key="selected_years")
with f4:
    st.button("↻ Reset filters",use_container_width=True,on_click=reset_filters)
indicator_information=INDICATORS[selected_indicator]
st.caption(f"{indicator_information['description']} · Data is retrieved from the World Bank API and cached for one hour.")
if not selected_countries:
    st.warning("Please select at least one European country.");st.stop()
if len(selected_countries)>10:
    st.warning("Please select no more than 10 countries so the charts remain readable.");st.stop()
indicator_code=indicator_information["code"];indicator_unit=indicator_information["unit"]
start_year,end_year=selected_years
selected_country_codes=[COUNTRIES[c] for c in selected_countries]
with st.spinner("Retrieving data from the World Bank API..."):
    try: df=get_world_bank_data(selected_country_codes,indicator_code,start_year,end_year)
    except RuntimeError as error:
        st.error(str(error));st.info("Wait a moment and refresh the page. The public API may occasionally respond slowly.");st.stop()
if df.empty:
    st.warning("The World Bank API did not return data for this combination of countries, indicator and years.");st.stop()
latest_values=(df.sort_values("Year").groupby(["Country","Country_Code"],as_index=False).tail(1).sort_values("Value",ascending=False))
st.markdown(f'<div class="section-title">{selected_indicator}</div>',unsafe_allow_html=True)
card_columns=st.columns(min(len(latest_values),5))
for index,(_,row) in enumerate(latest_values.head(5).iterrows()):
    with card_columns[index]: st.metric(label=f"{row['Country']} · {row['Year']}",value=format_value(row["Value"],indicator_unit))
if len(latest_values)>5: st.caption("Cards show the five highest latest values. All selected countries remain visible below.")

st.markdown('<div class="section-title">Latest European comparison</div>',unsafe_allow_html=True)
left_column,right_column=st.columns([1,1.35])
with left_column:
    bar_data=latest_values.sort_values("Value",ascending=True)
    fig_bar=px.bar(bar_data,x="Value",y="Country",orientation="h",color="Value",color_continuous_scale=["#D9F0E3","#75C9A3","#2E8B62","#0D4F36"],text_auto=".3s",hover_data={"Year":True,"Country_Code":False})
    style_chart(fig_bar,f"Latest {selected_indicator.lower()}",500,False);fig_bar.update_layout(coloraxis_showscale=False)
    fig_bar.update_xaxes(title=selected_indicator,gridcolor=GRID_COLOR,**axis_format(indicator_unit));fig_bar.update_yaxes(title="")
    st.plotly_chart(fig_bar,use_container_width=True)
with right_column:
    map_data=latest_values.copy()
    map_data["Latitude"]=map_data["Country_Code"].map(lambda c:CAPITALS.get(c,(None,None,None))[0])
    map_data["Longitude"]=map_data["Country_Code"].map(lambda c:CAPITALS.get(c,(None,None,None))[1])
    map_data["Capital"]=map_data["Country_Code"].map(lambda c:CAPITALS.get(c,(None,None,None))[2])
    map_data=map_data.dropna(subset=["Latitude","Longitude"])
    fig_map=px.scatter_map(map_data,lat="Latitude",lon="Longitude",size="Value",size_max=50,hover_name="Country",hover_data={"Capital":True,"Year":True,"Value":":,.2f","Latitude":False,"Longitude":False},map_style="carto-positron",zoom=2.2,center={"lat":50,"lon":12})
    fig_map.update_traces(marker=dict(color=FOREST,opacity=.88,sizemin=7))
    fig_map.update_layout(title=dict(text=f"European geographic view: {selected_indicator}",x=.02,y=.97,xanchor="left",yanchor="top",font=dict(size=18,color=TEXT)),height=500,margin=dict(l=8,r=8,t=65,b=8),paper_bgcolor="rgba(0,0,0,0)",showlegend=False)
    st.plotly_chart(fig_map,use_container_width=True)

st.markdown('<div class="section-title">Historical trend</div>',unsafe_allow_html=True)
fig_trend=px.line(df,x="Year",y="Value",color="Country",markers=True,color_discrete_sequence=COLOR_SEQUENCE,hover_data={"Country_Code":False,"Indicator":False})
style_chart(fig_trend,f"{selected_indicator} over time",470,True)
fig_trend.update_traces(line=dict(width=3),marker=dict(size=6),hovertemplate="<b>%{fullData.name}</b><br>Year: %{x}<br>Value: %{y:,.2f}<extra></extra>")
y_axis_settings=axis_format(indicator_unit)
fig_trend.update_yaxes(title=selected_indicator,gridcolor=GRID_COLOR,zerolinecolor=GRID_COLOR,**y_axis_settings)
fig_trend.update_xaxes(title="Year",dtick=2,gridcolor=GRID_COLOR)
st.plotly_chart(fig_trend,use_container_width=True)

with st.expander("View and download the API data"):
    table_data=df[["Country","Country_Code","Year","Indicator","Value"]].sort_values(["Year","Country"],ascending=[False,True])
    st.dataframe(table_data,use_container_width=True,hide_index=True,column_config={"Country_Code":st.column_config.TextColumn("Country code"),"Value":st.column_config.NumberColumn(selected_indicator,format="%.2f")})
    csv_data=table_data.to_csv(index=False).encode("utf-8")
    file_name=selected_indicator.lower().replace(" ","_").replace("₂","2")+"_world_bank_europe.csv"
    st.download_button("Download selected data as CSV",data=csv_data,file_name=file_name,mime="text/csv")
st.caption(f"Showing {len(df):,} observations for {len(selected_countries)} selected European countries. Data source: World Bank Indicators API.")
