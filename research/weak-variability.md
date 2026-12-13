@def title = "Measuring weak variability"
@def descr = "Noise can distort the variability shape we seek to understand. Simulations, detection limits, and SFIRA establish how weak signals can be measured reliably."
@def research_page = true
@def hasgallery = true

[Research](/research/) / Variability physics

~~~<section class="research-theme research-work"><p class="research-eyebrow">VARIABILITY PHYSICS</p>~~~

# Recovering weak variability beneath the noise

Testing short-timescale departures from a DRW requires reliable measurements of the structure-function shape where intrinsic variability is weakest. A noise-induced flattening can hide a real departure, while estimator biases can distort the inferred shape. Measuring weak variability reliably is therefore essential for deciding which patterns are intrinsic to the source and can be used to test accretion models.

When intrinsic variations are smaller than the photometric uncertainties, different estimators can give very different answers. In **Su et al. (2026)**, simulated DRW and CARMA(4,2) light curves reveal biases in commonly used structure-function estimators. We quantify an artificial noise floor and an idealized detection limit, and show how Bayesian likelihood inference can recover weak signals more reliably when the photometric errors are accurately calibrated.


~~~
<figure class="research-figure">
<p class="sf-model">Damped random walk (DRW)</p>
<div class="sf-comparison">
<a href="/assets/research/su2026/drw_sigma0.005_k16.pdf" aria-label="Open the K16 comparison as a PDF"><img src="/assets/research/su2026/drw_sigma0.005_k16.png" alt="K16 recovers an almost flat structure function above the true weak-variability signal." loading="lazy" width="1305" height="1213"></a>
<a href="/assets/research/su2026/drw_sigma0.005_p92.pdf" aria-label="Open the P92 comparison as a PDF"><img src="/assets/research/su2026/drw_sigma0.005_p92.png" alt="P92 follows the true structure function at longer lags but shows upward bias and discarded negative-variance realizations at short lags." loading="lazy" width="1305" height="1213"></a>
<a href="/assets/research/su2026/drw_sigma0.005_s17.pdf" aria-label="Open the S17 comparison as a PDF"><img src="/assets/research/su2026/drw_sigma0.005_s17.png" alt="S17 closely tracks the true structure function, with broader uncertainty at the shortest lags." loading="lazy" width="1305" height="1213"></a>
</div>
<figcaption>Recovering weak variability from noisy light curves. A damped random walk with an intrinsic amplitude of 0.005 mag is measured with typical photometric uncertainties of about 0.013 mag. Black circles show the true structure function; gray crosses show the observed one. The three panels compare the K16, P92, and S17 estimators. Click a panel to enlarge it or open the PDF.</figcaption>
</figure>
~~~


## Beyond a DRW: CARMA(4,2)

The CARMA(4,2) simulations test a different intrinsic structure-function shape. K16 and P92 flatten above the true short-lag signal, while S17 captures the growing uncertainty as the signal weakens.


~~~
<figure class="research-figure">
<p class="sf-model">CARMA(4,2)</p>
<div class="sf-comparison">
<a href="/assets/research/su2026/carma42_sigma0.010_k16.pdf" aria-label="Open the CARMA(4,2) K16 comparison as a PDF"><img src="/assets/research/su2026/carma42_sigma0.010_k16.png" alt="K16 recovers the longer-lag CARMA structure function but flattens above the true signal at short lags." loading="lazy" width="1291" height="1213"></a>
<a href="/assets/research/su2026/carma42_sigma0.010_p92.pdf" aria-label="Open the CARMA(4,2) P92 comparison as a PDF"><img src="/assets/research/su2026/carma42_sigma0.010_p92.png" alt="P92 overestimates the weak CARMA signal at short lags and follows the true structure function at longer lags." loading="lazy" width="1291" height="1213"></a>
<a href="/assets/research/su2026/carma42_sigma0.010_s17.pdf" aria-label="Open the CARMA(4,2) S17 comparison as a PDF"><img src="/assets/research/su2026/carma42_sigma0.010_s17.png" alt="S17 follows the CARMA structure function at longer lags, with broad uncertainty in the weakest short-lag signal." loading="lazy" width="1291" height="1213"></a>
</div>
<figcaption>The same estimator comparison for a CARMA(4,2) process with an intrinsic amplitude of 0.010 mag. This model has a different intrinsic structure-function shape from a DRW. K16 and P92 flatten above the true signal at short lags; S17 shows broader uncertainty where the intrinsic variability is weakest. Symbols and estimator order are the same as above. Click a panel to enlarge it or open the PDF.</figcaption>
</figure>
~~~

The comparison illustrates why estimator choice matters. **K16** suffers from noise–signal degeneracy; **P92** can overestimate weak variability when negative noise-subtracted variances are discarded. **S17** recovers the signal more reliably in these simulations. Accurate photometric error calibration remains essential.

## Noise floor and detection limit

Discarding negative noise-subtracted variances produces an artificial P92 floor. In the noise-dominated limit, its approximate median is (Su et al. 2026, Eq. 12)

$$
\mathrm{SF}_{\mathrm{floor}}
\approx 0.821\sqrt{2}\,\bar{e}
\left(\frac{2}{N_{\mathrm{pair}}}\right)^{1/4}.
$$

The idealized Cramér–Rao threshold for an $n\sigma$ detection of intrinsic variability is (Eq. 14)

$$
\frac{\sigma_x}{\bar{e}}
\gtrsim \sqrt{n}\,
\left(2N_{\mathrm{pair}}\right)^{-1/4}.
$$

Here, $\bar{e}$ is the typical single-epoch photometric uncertainty, $N_{\mathrm{pair}}$ is the number of measurement pairs in a time-lag bin, and $\sigma_x$ is the intrinsic variability amplitude in the convention $\mathrm{SF}_{\mathrm{int}}=\sqrt{2}\sigma_x$. The second expression assumes independent pairs and accurately known photometric errors; correlations between pairs and error-calibration uncertainties can limit its applicability to real light curves. Both expressions scale as $N_{\mathrm{pair}}^{-1/4}$, so increasing the number of pairs improves sensitivity only slowly.

The accompanying Python package, **SFIRA** (Structure Function Inference and Recovery Algorithm), provides the estimators, weak-variability diagnostics, and cadence-matched light-curve simulations.

~~~<div class="research-reference"><p class="reference-label">Reference</p>~~~

**Su et al. (2026), *Accurately Measuring Variability Properties from Noisy Light Curves*.**

[arXiv](https://arxiv.org/abs/2611.27236)

~~~</div>~~~

## Reliable photometry for time-domain surveys

The reliability of a variability measurement starts with the photometry. I work on ensemble relative photometric calibration and uncertainty estimation for WFST survey data. Reference-star light curves allow us to estimate epoch-dependent zero-point variations and assess photometric uncertainties, providing calibrated light curves for AGN variability studies.

~~~</section>~~~

[All research projects](/research/)
