#!/opt/anaconda3/bin/python3
# Adam Hughes
# 2023 May 23
####
## To run first 'chmod +x sunClock.py'
## Then run with ./sunClock.py
####

## set current time
import time
import datetime
import ephem
import pytz
import geocoder

# get current time
now = datetime.datetime.now()
nowt = now.time()
print(f"{nowt} time")

# get coordinates
import geocoder
g = geocoder.ip('me')
print(f"{g.latlng} IP address location")

## show coordinates on map
import folium
m = folium.Map(location=g.latlng)
m.save('index.html')

# calculate sunrise from g.latlng
import ephem
o = ephem.Observer()
o.lat = str(g.latlng[0])
o.long = str(g.latlng[1])
s = ephem.Sun()
s.compute()
#print(ephem.localtime(o.next_rising(s)))
#print(ephem.localtime(o.next_setting(s)))
# calculate solar noon from g.latlng
o.date = ephem.now()
s.compute(o)
#print(ephem.localtime(o.next_transit(s)))

# subtract 12 hours from solar noon
solar_time = now.replace(tzinfo=None) - (ephem.localtime(o.next_transit(s)) - datetime.timedelta(hours=36))
print(f"{solar_time} solar time")

# subtract sunrise from solar noon
srmsn = ephem.localtime(o.next_transit(s)) - ephem.localtime(ephem.now())
print(f"{srmsn} until solar noon in {g[0]}")

# subtract current time from sunset
ctmss = ephem.localtime(o.next_setting(s)) - ephem.localtime(ephem.now())
print(f"{ctmss} until sunset in {g[0]}")

# put all of this in a while loop that runs every second
