"""Every raw file the project uses: where it comes from and what it measures."""

OWID = "https://ourworldindata.org/grapher/{}.csv?useColumnShortNames=true"
OECD = "https://sdmx.oecd.org/public/rest/data/{}?format=csvfile"
GHO = "https://ghoapi.azureedge.net/api/{}"


def owid(slug):
    return OWID.format(slug)


# file name -> (address, original publisher, what it measures)
SOURCES = {
    # money
    "maddison_gdp.csv": (owid("gdp-per-capita-maddison-project-database"), "Maddison Project Database 2023, via Our World in Data", "GDP per person, 2011 international dollars"),
    "WDI_CSV.zip": ("https://databank.worldbank.org/data/download/WDI_CSV.zip", "World Bank, World Development Indicators", "All World Bank indicators"),
    "wgi_corruption.json": ("https://api.worldbank.org/v2/country/all/indicator/GOV_WGI_CC.EST?format=json&per_page=20000&source=3", "World Bank, Worldwide Governance Indicators", "Control of corruption"),
    "wb_unemployment_national.json": ("https://api.worldbank.org/v2/country/all/indicator/SL.UEM.TOTL.NE.ZS?format=json&per_page=20000", "World Bank, World Development Indicators", "Unemployment from national surveys, used to find the years with real records"),
    # conflict and food prices
    "ucdp_organized_violence_26_1.zip": ("https://ucdp.uu.se/downloads/organizedviolencecy/organizedviolencecy-261-csv.zip", "Uppsala Conflict Data Program, version 26.1", "Deaths from organized violence in each country and year"),
    "fao_consumer_prices.zip": ("https://bulks-faostat.fao.org/production/ConsumerPriceIndices_E_All_Data_(Normalized).zip", "FAO, FAOSTAT consumer price indices", "Food prices and general prices, by month"),
    # wealth, debt and housing
    "wid_all_data.zip": ("https://wid.world/bulk_download/wid_all_data.zip", "World Inequality Database", "Income and wealth shares"),
    "WS_TC_csv_flat.zip": ("https://data.bis.org/static/bulk/WS_TC_csv_flat.zip", "Bank for International Settlements, total credit", "Household debt, percent of GDP"),
    "oecd_house_prices.csv": (OECD.format("OECD.ECO.MPD,DSD_AN_HOUSE_PRICES@DF_HOUSE_PRICES,1.0/all"), "OECD, analytical house prices", "House price to income index"),
    # mental health
    "who_mdb_suicide.csv": (owid("suicide-rate-who-mdb"), "WHO Mortality Database, via Our World in Data", "Registered suicide deaths, age standardised, per 100,000"),
    "who_ghe_suicide.json": (GHO.format("MH_12"), "WHO Global Health Observatory", "Estimated suicide rate, age standardised, per 100,000"),
    "whr_life_satisfaction.csv": (owid("happiness-cantril-ladder"), "World Happiness Report (Gallup), via Our World in Data", "Life satisfaction, 0 to 10"),
    "wvs_happy.csv": (owid("share-of-people-who-say-they-are-happy"), "World and European Values Surveys, via Our World in Data", "Percent who are very or rather happy"),
    # the same people, twice
    "gfs_all_countries_wave2.csv": ("https://osf.io/download/vrejf/", "Global Flourishing Study (Gallup, Harvard, Baylor), waves 1 and 2", "Answers of 207,919 adults, open non-sensitive file"),
    # social ties
    "wvs_trust.csv": (owid("self-reported-trust-attitudes"), "World and European Values Surveys, via Our World in Data", "Percent who say most people can be trusted"),
    "whr_panel_2005_2023.xls": ("https://web.archive.org/web/2024id_/https://happiness-report.s3.amazonaws.com/2024/DataForTable2.1.xls", "World Happiness Report 2024 (Gallup World Poll), archived copy", "Life satisfaction, social support, positive and negative feelings by year"),
    "one_person_households.csv": (owid("one-person-households"), "UN and national statistics, via Our World in Data", "Percent of households with one person"),
    "marriage_rate.csv": (owid("marriage-rate-per-1000-inhabitants"), "UN, OECD and Eurostat, via Our World in Data", "Marriages per 1,000 people"),
    "divorce_rate.csv": (owid("divorces-per-1000-people"), "UN, OECD and Eurostat, via Our World in Data", "Divorces per 1,000 people"),
    # people and work
    "WPP2024_Demographic_Indicators_Medium.csv.gz": ("https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/WPP2024_Demographic_Indicators_Medium.csv.gz", "UN World Population Prospects 2024", "Population, fertility, life expectancy, median age"),
    "working_hours.csv": (owid("annual-working-hours-per-worker"), "Huberman and Minns; Penn World Table, via Our World in Data", "Hours worked per worker per year"),
}
