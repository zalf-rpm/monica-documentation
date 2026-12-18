# N uptake

The N uptake of the crop from soil is modeled following an idea of Kersebaum (1989). The crop’s daily N requirement is calculated using:

[N\_{pot} = \\left( N\_{target} \\cdot W + N\_{max , root} \\cdot W\_{root} + N\_{target} \\cdot \\frac{W_b}{p_N} - N\_{crop}^{\*} \\right) \\cdot \\Delta t]

(N\_{pot}) Daily N uptake potential ([kg , N , ha^{-1}])\
(N\_{target}) Maximum N concentration in above-ground plant parts ([kg , N ,kg , TM^{-1}])\
(W) Above-ground dry matter biomass ([kg , N , ha^{-1}])\
(N\_{max , root}) Maximum N concentration in the root ([kg , N ,kg , TM^{-1}])\
(W\_{root}) Root dry matter biomass ([kg , N , ha^{-1}])\
(W_b) Below-ground dry matter biomass (not root) ([kg , N , ha^{-1}])\
(p_N) N distribution coefficient\
(N\_{crop}^{\*}) Total crop N content in the past time step ([kg , N , ha^{-1}])\
(\\Delta t) Time step ([d])

Its maximum amount is `max_crop_n_demand` of the crop module parameters (MONICA 3: `MaxCropNDemand`, (6 , kg , N , ha^{-1} , d^{-1})). The daily N uptake is determined by the root length and a threshold which decreases linearly with the plant’s ontogenesis and thus considers the decreasing fraction of active root surface as compared to transport roots.

[\\Delta N\_{lim} = L\_{root} \\cdot \\left( N\_{up , max} - \\frac{DD\_{act}}{DD\_{crop}} \\right)]

(\\Delta N\_{lim}) Limit of the daily N uptake ([kg , N , m^{-2}])\
(L\_{root}) Total root length ([m , m^{-2}])\
(N\_{up , max}) Plant-specific maximum N uptake (`max_n_uptake_parameter`) ([kg , N , m , root^{-1}])\
(DD\_{act}) Actual temperature sum ([^{\\circ}C , d])\
(DD\_{crop}) Plant-specific total temperature sum ([^{\\circ}C , d])

It is assumed that N is taken up solely in the form of nitrate. In this form it is convectively transported in the upward stream of transpiration water.

[N\_{konv , max} = \\sum\_{z=1}^{Q \\cdot R_z} T_z \\cdot c_z \\cdot \\Delta z \\cdot \\Delta t]

(N\_{konv , max}) Maximum convective N uptake ([kg , N , m^{-2}])\
(R_z) Rooting depth ([m])\
(q) Ratio absolute to simulated rooting depth\
(T_z) Transpiration ([mm])\
(c_z) N concentration in the soil solution ([kg , N , m^{-3}])\
(\\Delta z) Layer depth ([m])\
(\\Delta t) Time step ([d])

In case the convective supply exceeds the crop’s uptake potential, N uptake will be calculated in the single layers as:

[N\_{konv_z} = T_z \\cdot c_z \\cdot \\frac{N\_{pot}}{N\_{konv,max}} \\cdot \\Delta z \\cdot \\Delta t]

(N\_{konv_z}) Daily convective N uptake from the soil layer (z) ([kg , N , m^{-2}])\
(T_z) Transpiration from layer (z) ([mm])\
(c_z) N concentration in the soil solution ([kg , N , m^{-3}])\
(N\_{pot}) Daily N uptake potential ([kg , N , ha^{-1}])\
(N\_{konv,max}) Maximum convective N uptake ([kg , N , m^{-2}])\
(\\Delta z) Layer depth ([m])\
(\\Delta t) Time step ([d])

In case the convective N supply does not satisfy the uptake potential, an additional supply via diffusion will be considered (Baldwin et al., 1973) whose maximum contribution is calculated as follows:

[N\_{diff , max} = \\sum\_{z=1}^{q \\cdot R_z} N\_{diff , max_z} = \\sum\_{z=1}^{q \\cdot R_z} 2 \\cdot \\pi \\cdot r_w \\cdot \\Lambda_z \\cdot D \\cdot \\frac{c_z - c\_{min}} {r_z} \\cdot \\Delta z \\cdot \\Delta t]

(N\_{diff , max}) Maximum diffusive N uptake ([kg , N , m^{-2}])\
(R_z) Rooting depth ([m])\
(q) Ratio absolute to simulated rooting depth\
(N\_{diff , max_z}) Maximum diffusive N uptake from soil layer (z) ([kg , N , m^{-2}])\
(r_w) Root radius ([m])\
(\\Lambda_z) Root length density in layer (z) ([m , m^{-3}])\
(D) Effective dispersion coefficient ([m^2 , d^{-1}])\
(c_z) N concentration in the soil solution ([kg , N , m^{-3}])\
(c\_{min}) Minimum N concentration at the root surface (1.4·10–6) ([kg , N , m^{-3}])\
(r_z) Half distance between roots ([m])\
(\\Delta z) Layer depth ([m])\
(\\Delta t) Time step ([d])

using half the distance between neighbouring roots, for which an equal distribution is assumed:

[r_z = (\\pi \\cdot \\Lambda_z)^{-0.5}]

(r_z) Half distance between roots ([m])\
(\\Lambda_z) Root length density in layer (z) ([m , m^{-3}])

and the effective dispersion coefficient:

[D= \\frac{1}{\\tau} \\cdot D_0 + D_v \\cdot \\vert \\frac{q}{\\theta}\\vert]

(D) Effective dispersion coefficient ([m^2 , d^{-1}])\
(\\tau) Tortuosity\
(D_0) Diffusion coefficient in solution (`diffusion_coefficient_standard`, 2.14·10-4) ([m^2 , d^{-1}])\
(D_v) Dispersion length (`dispersion_length`, 0.049) ([m])\
(q) Water flux density ([m^2 , d^{-1}])\
(\\theta) Volumetric water content ([m^3 , m^{-3}])

where

[\\tau = \\frac {\\theta}{a \\cdot e^{b \\cdot \\theta}}]

(\\tau) Tortuosity\
(\\theta) Volumetric water content ([m^3 , m^{-3}])\
(a, b) Factors

In case the additional diffusive supply exceeds the crop’s uptake potential, it will be distributed over the soil layers, only limited by the uptake potential.

[ N\_{diff_z} = (N\_{pot} - N\_{konv , max}) \\cdot \\frac{N\_{diff , max_z}}{N\_{diff , max}}]

(N\_{diff_z}) Daily diffusive N uptake from the soil layer (z) ([kg , N , m^{-2}])\
(N\_{pot}) Daily N uptake potential ([kg , N , m^{-2}])\
(N\_{konv , max}) Maximum convective N uptake ([kg , N , m^{-2}])\
(N\_{diff , max_z}) Maximum diffusive N uptake from soil layer (z) ([kg , N , m^{-2}])\
(N\_{diff , max}) Maximum diffusive N uptake ([kg , N , m^{-2}])

The daily N uptake is finally calculated from:

[N\_{up_z} = N\_{konv_z} + N\_{diff_z} ,,,,,,,,,,, N\_{up_z} \\leq N_z - N\_{min,av}]

(N\_{up_z}) Daily N uptake from soil layer (z) ([kg , N , m^{-2}])\
(N\_{konv_z}) Daily convective N uptake from soil layer (z) ([kg , N , m^{-2}])\
(N\_{diff_z}) Daily diffusive N uptake from soil layer (z) ([kg , N , m^{-2}])\
(N_z) N content of the soil layer (z) ([kg , N , m^{-2}])\
(N\_{min,av}) Minimum available N content in the soil layer (z) (`minimum_available_n` of the crop module parameters) ([kg , N , m^{-2}])

and

[N\_{up} = \\sum\_{z=1}^{q \\cdot R_z} N\_{up_z}]

(N\_{up}) Daily N uptake ([kg , N , m^{-2}])\
(R_z) Rooting depth ([m])\
(q) Ratio of absolute to simulated rooting depth\
(N\_{up_z}) Daily N uptake from soil layer (z) ([kg , N , m^{-2}])

______________________________________________________________________

#### References

- Baldwin, J.P. et al. (1973): Uptake of solutes by multiple root systems from soil. III. A model for calculating the solute uptake by a randomly dispersed root system developing in a finite volume of soil. Plant Soil 38, 621 – 635.
- Groot, J.J.R. (1987): Simulation of nitrogen balance in a system of winter wheat and soil. Simulation Report CABO-TT 13. Centre for agrobiological research and Department of Theoretical Production Ecology, Landwirtschaftliche Universität Wageningen, Niederlande.
- Kersebaum, K.C. (1989): Die Simulation der Stickstoff-Dynamik von Ackerböden. Dissertation, Universität Hannover, p. 143.
