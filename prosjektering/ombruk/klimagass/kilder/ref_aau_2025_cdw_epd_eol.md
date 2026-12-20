---
kilde: Nielsen et al. (2025): Evaluating the environmental impact of construction waste – EoL scenarios in EPDs, Building and Environment 280, 113159
url: https://vbn.aau.dk/ws/files/780005791/Open_Acces_Article.pdf
hentet: 2026-12-20
sider: PDF-side 2, 6, 7
format: pdftotext -layout av utvalgte sider; tegnfeil fra PDF kan forekomme
---


<!-- PDF-side 2 -->

                                  Building and Environment 280 (2025) 113159
                                   Contents lists available at ScienceDirect

                           Building and Environment

                       journal homepage: www.elsevier.com/locate/buildenv

Evaluating the environmental impact of construction waste: A
comprehensive analysis of End-of-Life scenarios in Environmental
Product Declarations

Lea Hasselsteen * , Emilie Brisson Stapel , Harpa Birgisdo�ttir , Christian Grau S�rensen ,
Kai Kanafani

Department of the Built Environment, Aalborg University, 2450 Copenhagen, Denmark

ARTICLE INFO           ABSTRACT

Keywords:              Understanding and managing greenhouse gas emissions (GHGe) related to waste management in construction is
End of life stages     essential for reducing the sector's environmental impact. Here, environmental product declarations (EPD) play
Life cycle assessment  an influential role in the currently emerging carbon regulation of buildings. However, impact indicators for
EN15804                products in available EPDs are based on varying waste management practices across different regions, resulting
EPD database           in significant uncertainties in Life Cycle Assessment (LCA) results for practitioners and researchers. This research
Waste management       analyses 16,801 datasets from the largest European EPD aggregator, excluding inconsistent or incomplete data.
                       The datasets were categorised into 114 product categories and consolidated into 20 waste fractions based on
                       Danish practices, resulting in 4696 usable datasets. Correlation analysis of the end-of-life (EoL) stage across four
                       regions revealed statistically significant patterns for specific waste fractions, emphasising the need to define
                       regional differences in EoL assessments. Building services exhibited the highest emission factor (EF) at 5411 kg
                       CO2e/tonne, while soil showed the lowest at 14.7 kg CO2e/tonne. EFs varied from 36 % to 399 %. The pro
                       duction stage (A1�3) contributed 80 % of total EF, followed by waste processing (C3) at 19 %, disposal (C4) at 1
                       %, and transport (C2) at 1 %. Reuse, recycling, and energy recovery (D) contributed -16 % to the total EF. The
                       study proposes regional EFs for construction waste based on a solid statistical foundation to enhance local LCA
                       applications and promote a circular economy. Beyond carbon emissions, the results also demonstrate the
                       importance of including other environmental impact categories for developing effective waste management
                       strategies while avoiding burden shifting.

1. Introduction                                                             waste, and the waste sector contributes about 3 % to global greenhouse
                                                                            gas emissions (GHGe) [4]. In the United States alone, 600 million tons of
    The construction industry significantly contributes to global envi      C&D debris were generated in 2018, more than twice the amount of
ronmental impacts, particularly through the generation of construction      municipal solid waste [5]. Furthermore, the environmental impacts
and demolition (C&D) waste. The management of this waste varies             caused by landfilling C&D waste are projected to increase by 20.2 % by
widely across different regions and is influenced by local regulations,     2025, highlighting the urgent need for improved waste management
economic conditions, and available technologies. Traditional waste          practices that embrace circularity [6].
management practices such as landfilling remain prevalent in many
parts of the world, leading to substantial environmental burdens,               Life Cycle Assessment (LCA) has emerged as a critical tool for
including greenhouse gas emissions, soil and water contamination, and       quantifying the environmental impacts of construction [7,8]. LCA pro
resource depletion [1,2]. For instance, in Europe, stringent regulations    vides a comprehensive framework for assessing the environmental
have driven higher recycling and reuse rates, whereas landfilling is still  performance of products and processes from cradle to grave, encom
dominant in other regions like Asia and Africa [3].                         passing all stages from raw material extraction to end-of-life disposal.
                                                                            This methodology is valuable in the construction sector, where it can
    Construction generates an estimated third of the world's overall        help identify the most sustainable waste management practices and

  * Corresponding author.
     E-mail address: leahn@build.aau.dk (L. Hasselsteen).

https://doi.org/10.1016/j.buildenv.2025.113159
Received 12 March 2025; Received in revised form 2 May 2025; Accepted 9 May 2025
Available online 9 May 2025
0360-1323/� 2025 The Author(s). Published by Elsevier Ltd. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).


<!-- PDF-side 6 -->

L. Hasselsteen et al.                                                                                              Building and Environment 280 (2025) 113159

minimising environmental impact, are shared by other Nordic countries                       
[32]. This common regulatory framework helps create a unified strategy
for waste segregation and management, making Danish regulations a                   SEij =     s2i + s2j                                 (3)
reliable benchmark for the entire Nordic market.                                               ni nj

    The final data n, therefore, consists of 4696 datasets, with samples j          where ni and nj are the sample sizes of markets i and j. The critical value
for each waste fraction i: asphalt (j = 154), bricks and tiles (j = 256),           (q) is determined from the Studentised range distribution, which de
cardboard (j = 2), ceramics (j = 66), concrete (j = 820), doors and
windows (j = 187), foam insulation (j = 165), glass (j = 42), gypsum (j =           pends on the number of groups and degrees of freedom. The confidence
83), hazardous waste (j = 339), inert (j = 484), building services (j =
638), landfill (j = 70), metal (j = 548), mineral wool (j = 262), com               interval for the difference between each pair of group means (Xi - Xj) is
bustibles (j = 132), plastic (j = 203), roofing sheets (j = 44), soil (j = 39),
and wood (j = 162). Products such as doors and windows and building                 calculated using the formula:
services consist of multiple materials but are categorised separately as
they are not sorted into material fractions on site. Clarification of source        (       )
sorting, detailing the product categories within each waste fraction, and              Xi - Xj � qSEij                                   (4)
information on the connections with program operators' categorisations
are provided in the supplementary material, Table S2.                                   Significant differences are identified if the confidence interval does
                                                                                    not include zero. The test results were used to identify significant dif
2.4. Data analysis                                                                  ferences in GWP scores between various geographical regions, helping
                                                                                    to highlight the impact of location on environmental performance.
Data analysis was conducted to explain the attributes from the
                                                                                        The waste fractions' contribution to the construction process stage
different EoL life cycle modules (C2, C3, C4, and D) in the datasets,               (module A5) is examined by the sum of the production stage (modules
                                                                                    A1�3) of the construction products and the EoL stage of the construction
firstly by combining the values for C3 and C4 within each dataset to                products from waste transport to grave (modules C2�4) reported in kg
                                                                                    CO2e/tonne of waste. Since the aim of this study focused on construction
obtain a common result for waste processing and disposal. This com                  waste during the construction process stage, the demolition module (C1)
                                                                                    from the EoL stage was not included. The benefits and load beyond the
bined value was then used to visualise the variations for the different             system boundary are also examined for separate reporting in module D
                                                                                    when conducting a building LCA, according to EN15978 [35]. This re
modules across all datasets for the different waste fractions. To quantify          fers to potential environmental impacts or benefits after the life cycle
                                                                                    ends, such as energy recovery from incineration, material recycling or
the variation, we calculated the standard deviation within each fraction            reuse, and avoided production of virgin materials. These impacts are not
                                                                                    part of the direct life cycle but still affect the environment, so they are
for the sum of the modules C2, C3�4, and D. To quantify the variation,              reported separately (Fig. 3).

we calculated the standard deviation () within each fraction for the sum                To calculate the correlation between impact indicators, we first
                                                                                    normalised the LCA results for the life cycle modules A1�3, C2, and C3�4
of the modules C2, C3�4, and D using the formula:                                   across the waste fractions. This normalisation was performed using a
                                                                                    global normalisation factor, which allows for comparing results on a
 =    N-11 i=N1(xi-x)2                             (1)                              standard scale. The global normalisation factors were derived from
                                                                                    extensive data on global emissions and resource extraction, ensuring
where N is the number of data points, xi represents each data point, and            that the results represent global environmental impacts [36]. Subse
x is the mean of the data points. Subsequently, the mean for each frac              quently, we assessed the importance of reuse, recovery, and recycling
tion was calculated for each life cycle module. Finally, the combined C3            (module D) for the different waste fractions. The relative importance
and C4 values were separated back into individual C3 and C4 values                  was quantified by comparing the LCA results with and without the in
based on their respective percentages. This method allows for a                     clusion of module D for all impact indicators. This comparison highlights
comprehensive analysis of the variations and trends in the EoL life cycle           the potential environmental benefits of incorporating reuse, recovery,
modules across different waste fractions.                                           and recycling processes, emphasising their role in reducing overall
                                                                                    environmental impacts.
    To ensure the robustness of our data analysis, we implemented an
outlier removal process for each fraction in our dataset. Specifically, we          3. Results and discussion
identified outliers in the specified waste fractions by calculating each
fraction's interquartile range (IQR). We determined each fraction's first           3.1. Waste fractions and GHGe per life cycle module
quartile (Q1) and the third quartile (Q3). The IQR was computed as the
difference between Q3 and Q1. We then established the lower and upper                   Understanding GHGe across waste fractions is crucial for effective
bounds for acceptable data points as:                                               waste management. Fig. 4 illustrates the GHGe expressed in kg CO2e/
                                                                                    tonne for each waste fraction, distributed across the life cycle modules:
Q1 - 1.5IQR and Q3 + 1.5IQR                        (2)                              waste transport (C2), waste processing and disposal (C3�4), and benefits
                                                                                    and loads of reuse, recovery, and recycling (D). This figure highlights the
    Data points falling outside these bounds were considered outliers and           variation in environmental impacts associated with different waste
were replaced with empty values to prevent them from skewing the                    fractions, as captured by the various datasets applicable to each fraction.
analysis [33]. In the analysis, 70 outliers were removed, leaving the total         The red triangle in each graph represents the average GHGe of the
number of datasets at 4626. This method ensures that the dataset re                 datasets within each fraction, and the number of datasets available for
mains representative of the underlying trends without the influence of              each waste fraction is indicated in parentheses in the legend.
extreme values.
                                                                                        The analysis reveals significant variations in GHGe both across and
    Regarding the geographical characteristics of the datasets, their GWP           within waste fractions. For example, concrete exhibits relatively low
score was compared using the Games-Howell test. This non-parametric                 emissions with minimal variation across all life cycle modules despite
method is particularly suitable for performing multiple comparisons                 encompassing a substantial number of datasets totalling 777. In
among group means when sample sizes are unequal and variances are                   contrast, wood demonstrates a higher GHGe with substantial variability.
not assumed to be equal. The Games-Howell test [34] calculates the                  Specifically, the average GHGe for concrete in module C3�4 is 1.2 kg
critical difference between each pair of means, allowing for robust group           CO2e/tonne, while for wood, it is 1410.0 kg CO2e/tonne. The relatively
comparisons. The test begins by calculating the mean and variance for
each group i. The standard error for the difference between each pair of
group means is then computed using the formula:

                                                                                 5


<!-- PDF-side 7 -->

L. Hasselsteen et al.                                                           Building and Environment 280 (2025) 113159

Fig. 3. Life cycle stages according to EN15978 [35]. The analysed data in this study stem from the modules marked in dark blue. They are required to calculate the
life cycle impacts of construction waste, which is then allocated to module A5, marked in purple.

high average GHGe from wood and cardboard waste processing can be               kg CO2e/tonne in Europe and 7.5 kg CO2e/tonne in the rest of the world
attributed to the release of sequestered biogenic carbon due to the - 1/        (RoW). These differences can be attributed to each region's prevalent
+1 approach for calculating the biogenic effects [37]. These differences        waste management practices. In the Nordic countries, foam insulation is
underscore the importance of material-specific considerations in LCA of         often source-separated as its own fraction, making it easier to recycle.
construction waste and identify which amount of waste in fractions              This leads to higher recycling rates, which can be energy-intensive and
should be minimised during construction to minimise the GHGe in the             result in relatively high GHGe for the EoL life cycle stages. In contrast,
construction installation process (A5). The observed variations are             Europe employs incineration over recycling to a higher degree, leading
evident in the uncertainties associated with using scenario-based data          to higher emissions. Globally, the lower emissions can be attributed to
sets to estimate upfront emissions. For example, the range of GHGe for          less stringent waste management practices and a higher reliance on
combustibles in module C3�4 spans from 0.01 to 2480.0 kg CO2e/tonne             landfilling, which typically results in lower immediate GHGe but may
with a mean of 559.3 kg CO2e/tonne, reflecting the influence of different       have other long-term environmental impacts.
waste processing scenarios. Comparing these findings with previous
studies [38,39] reinforces the variability in GHGe due to different waste           The high GHGe for the waste treatment of the cardboard and wood
management practices and regional differences. This highlights the need         fractions can be attributed to several common factors, as their EoL
to carefully select and apply datasets in LCA to ensure accurate and            scenarios have similar attributes. Both materials undergo energy-
representative results.                                                         intensive recycling processes: cardboard is pulped and reformed into
                                                                                new products, while wood is chipped and reprocessed into new wood
3.2. Identifying geographical differences                                       products or composites. These processes consume significant energy,
                                                                                contributing to GHGe. Additionally, when not recycled, cardboard and
    The variability within waste fractions can be attributed to differences     wood can end up in landfills, where they decompose anaerobically,
in waste management practices, regional variations in waste processing          producing methane, a potent greenhouse gas with a global warming
technologies, and the inherent properties of the materials themselves.          potential much higher than CO2. However, the most significant
We calculated the market differences in the dataset to analyse these            contributor to the explanation originates from the stored biogenic car
regional variations. Fig. 5(a) and (b) present heatmaps that visualise the      bon uptake during the production stage, which is emitted during the EoL
average GHGe during life cycle modules C2 to C4 for different waste             stages, significantly contributing to the overall GHGe.
fractions and the standard deviation in percentage of the GHGe in the
datasets distributed over various geographical markets. This analysis               The geographical differences in GHGe can be attributed to several
aimed to create an approach for calculating GHGe from on-site waste             factors, including variations in waste management practices, regional
management associated with life cycle module A5. However, it could              waste processing technologies, and the specific characteristics of the
also be used for more accurate EoL scenarios during the C phase of the          materials. For instance, the higher GHGe for combustibles in the Nordic
building life cycle, as the impacts of this phase depend on the building's      region (820.2 kg CO2e/tonne) may be due to the prevalent use of
location and waste management practices rather than the product-                incineration with energy recovery, which can result in higher emissions
specific emissions [40].                                                        than in other regions more reliant on landfilling for the included prod
                                                                                ucts. The standard deviation data (Fig. 5(b)) highlights the importance
    Fig. 5(a) shows the GHGe from EoL stages for different markets,             of considering the variability within datasets when conducting LCAs.
expressed in kg CO2e/tonne. The data is categorised into four                   High variability in the Nordic region for roofing sheets suggests that
geographical markets: Global, European, Nordic, and All (combined               various factors, including differences in waste collection, transportation,
sample). The results indicate significant geographical differences in           and processing methods, may influence the data.
GHGe for various waste fractions. For instance, the GHGe for asphalt is
relatively low across all markets, with 6.0 kg CO2e/tonne for the com               The standard deviation provides insight into the consistency and
bined dataset, 8.9 kg CO2e/tonne in Europe, and 5.8 kg CO2e/tonne in            reliability of the data. For instance, the standard deviation for European
the Nordics. However, the standard deviation in Fig. 5(b) shows that the        concrete is 0.7 kg CO2e/tonne, which is 16.5 % of the average GHGe.
results for the Nordic markets vary by 220.8 %, leading to a variation of       Asphalt has a standard deviation of 239.5 % and 220.8 % of the average
239.5 % when looking at all the datasets for asphalt. Concrete and soil         GHGe for the combined datasets and the Nordics. Bricks and tiles exhibit
also maintain low emissions across all markets, with the highest value          higher variability in the RoW (34.9 %) compared to the Nordic (2.4 %)
for the global market, with 7.2 and 6.3 kg CO2e/tonne, respectively.            and European regions (9.3 %). Glass shows a significant standard devi
                                                                                ation in the RoW of 767.8 %, indicating substantial data variability.
    Foam insulation demonstrates differences in GHGe across regions. In         Concrete maintains a relatively low standard deviation across all mar
the Nordic region, the GHGe is 40.0 kg CO2e/tonne, compared to 244.2            kets, as expected from Section 3.1, with the highest value being global,
                                                                                with 67.5 % of the average GHGe.

                                                                             6
