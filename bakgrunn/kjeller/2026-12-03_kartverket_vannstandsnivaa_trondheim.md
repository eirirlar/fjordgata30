---
kilde: "Kartverket, vannstand.kartverket.no tideapi (locationlevels), Trondheim (TRD), refcode=nn2000"
url: "https://vannstand.kartverket.no/tideapi.php?tide_request=locationlevels&lat=63.4365&lon=10.398&refcode=nn2000&lang=nb"
hentet: 2026-12-03
metode: curl, ordrett XML
---

# Vannstandsnivåer for Trondheim (Kartverket), NN2000

Verdier i cm over NN2000. Sjøkartnull (CD) ligger 174,2 cm under NN2000. Rammesøknadstegningene E-25 oppgir «Normal flo 2,6» og «Normal fjære 0,7»; det tilsvarer middel høyvann og middel lavvann over sjøkartnull (260,7 og ca. 75 cm), dvs. +0,86 og ca. −0,99 i NN2000.

```xml
<?xml version="1.0"?>
<tide>
<meta licenseurl="http://kartverket.no/data/lisens/"/>
<locationlevel unit="cm" reflevel="NN2000">
<location name="Trondheim" code="TRD" latitude="63.436500" longitude="10.398000" delay="0" factor="1.00" obsname="Trondheim" obscode="TRD" landlift="0.42"/>
<reflevel code="HIGHENDWL" value="334.9" name="Øvre estimat vannstand" descr="Øvre estimat vannstand" type="RETURN"/>
<reflevel code="HOWL" value="259.4" name="Høyeste observerte vannstand" descr="Den høyeste observerte vannstanden for denne målestasjonen." info="2.11.1971" type="OBS"/>
<reflevel code="1000YMAX" value="241.9" name="1000-års høyvann (stormflo)" descr="Ekstremt høyvann som i gjennomsnitt forventes en gang per 1000 år. " type="RETURN"/>
<reflevel code="200YMAX" value="231.6" name="200-års høyvann (stormflo)" descr="Ekstremt høyvann som i gjennomsnitt forventes en gang per 200 år. " type="RETURN"/>
<reflevel code="100YMAX" value="226.8" name="100-års høyvann (stormflo)" descr="Ekstremt høyvann som i gjennomsnitt forventes en gang per 100 år. " type="RETURN"/>
<reflevel code="50YMAX" value="221.8" name="50-års høyvann (stormflo)" descr="Ekstremt høyvann som i gjennomsnitt forventes en gang per 50 år." type="RETURN"/>
<reflevel code="20YMAX" value="214.6" name="20-års høyvann (stormflo)" descr="Ekstremt høyvann som i gjennomsnitt forventes en gang per 20 år. " type="RETURN"/>
<reflevel code="10YMAX" value="208.7" name="10-års høyvann (stormflo)" descr="Ekstremt høyvann som i gjennomsnitt forventes en gang per 10 år. " type="RETURN"/>
<reflevel code="5YMAX" value="202.0" name="5-års høyvann (stormflo)" descr="Ekstremt høyvann som i gjennomsnitt forventes en gang per 5 år. " type="RETURN"/>
<reflevel code="1YMAX" value="186.7" name="Årlig høyvann (stormflo)" descr="Ekstremt høyvann som i gjennomsnitt forventes en gang per år." type="RETURN"/>
<reflevel code="HAT" value="171.3" name="Høyeste astronomiske tidevann" descr="Høyeste mulige vannstand uten værets virkning" type="ASTROREF"/>
<reflevel code="MHWS" value="118.8" name="Middel spring høyvann" descr="Gjennomsnittet av observerte høyvann i tiden omkring ny- og fullmåne (springperiode). " type="ASTRO"/>
<reflevel code="MHW" value="86.4" name="Middel høyvann" descr="Gjennomsnittet av alle observerte høyvann i en periode på 19 år. " type="ASTROREF"/>
<reflevel code="MHWN" value="54.1" name="Middel nipp høyvann" descr="Gjennomsnittet av observerte høyvann i tiden omkring halvmåne (nipperiode). " type="ASTRO"/>
<reflevel code="NN2000" value="0.0" name="Normalnull 2000 (NN2000:2018)" descr="Nullnivå i det norske offisielle høydesystemet NN2000" type="REF"/>
<reflevel code="MSL" value="-6.2" epoch="1996-2014" name="Middelvann (1996-2014)" descr="Gjennomsnittlig høyde av sjøens overflate på et sted over en periode på 19 år" type="REF"/>
<reflevel code="MLWN" value="-66.4" name="Middel nipp lavvann" descr="Gjennomsnittet av observerte lavvann i tiden omkring halvmåne (nipperiode). " type="ASTRO"/>
<reflevel code="MLW" value="-98.8" name="Middel lavvann" descr="Gjennomsnittet av alle observerte lavvann i en periode på 19 år. " type="ASTRO"/>
<reflevel code="MLWS" value="-131.1" name="Middel spring lavvann" descr="Gjennomsnittet av observerte høyvann i tiden omkring ny- og fullmåne (springperiode). " type="ASTRO"/>
<reflevel code="CD" value="-174.2" name="Sjøkartnull" descr="Nullnivå for dybder i sjøkart og høyder i tidevannstabeller" type="REF"/>
<reflevel code="LAT" value="-174.2" name="Laveste astronomiske tidevann" descr="Laveste mulige vannstand under midlere meteorologiske forhold" type="ASTRO"/>
<reflevel code="1YMIN" value="-178.7" name="Årlig lavvann" descr="Ekstremt lavvann som i gjennomsnitt forventes en gang per år. " type="RETURN"/>
<reflevel code="5YMIN" value="-192.9" name="5-års lavvann" descr="Ekstremt lavvann som i gjennomsnitt forventes en gang per 5 år. " type="RETURN"/>
<reflevel code="LOWL" value="-197.6" name="Laveste observerte vannstand" descr="Den laveste observerte vannstanden for denne målestasjonen. " info="28.2.1994" type="OBS"/>
<reflevel code="20YMIN" value="-204.6" name="20-års lavvann" descr="Ekstremt lavvann som i gjennomsnitt forventes en gang per 20 år." type="RETURN"/>
</locationlevel>
</tide>

```
