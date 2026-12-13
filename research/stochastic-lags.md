@def title = "Stochastic interband lags"
@def descr = "Even with unchanged physical parameters, stochastic variability produces changing interband lags. Simulations compare the predictions of thermal fluctuations and reprocessing."
@def research_page = true
@def hasgallery = true

[Research](/research/) / Accretion-disk structure

~~~<section class="research-theme research-work"><p class="research-eyebrow">ACCRETION-DISK STRUCTURE</p>~~~

# Changing lags without a changing disk?

Accretion disks are too small and distant to resolve directly in most AGNs. By comparing brightness variations at different wavelengths, we can probe how their emitting regions are connected. Interband time delays offer a way to infer disk sizes and test models of disk structure—but interpreting them requires understanding how the variability is produced.

## Can interband lags reliably measure disk sizes?

Under the reprocessing picture, shorter-wavelength variations drive or precede longer-wavelength variations as radiation reaches different emitting regions. These delays offer a way to infer the sizes and wavelength-dependent structure of accretion disks that cannot be directly resolved. Establishing what the measured lag represents is therefore central to using continuum reverberation mapping to test accretion-disk models.


~~~
<figure class="concept-figure">
<div class="concept-scroll" tabindex="0" role="region" aria-label="Schematic reprocessing geometry and illustrative shorter- and longer-wavelength response curves with a relative time delay.">
<a href="/assets/research/concepts/disk-reprocessing.svg" target="_blank" rel="noopener" aria-label="Open full-size conceptual diagram"><img src="/assets/research/concepts/disk-reprocessing.svg" alt="Schematic reprocessing geometry and illustrative shorter- and longer-wavelength response curves with a relative time delay." width="1120" height="520" loading="lazy"></a>
</div>
<figcaption>In the reprocessing picture, a variable central source illuminates disk regions that contribute at different wavelengths. The curves illustrate delayed responses; they are not observations or a prediction for a particular AGN. This is one interpretation to test, not a unique explanation of measured lags. <a href="/assets/research/concepts/disk-reprocessing.svg" target="_blank" rel="noopener">View full size</a>.</figcaption>
<p class="concept-mobile-note">Swipe to explore the diagram.</p>
</figure>
~~~

**Does a changing lag necessarily imply a changing disk?** A measured lag may also depend on stochastic variability, the duration of the observations, and emission from outside the disk. In **Su et al. (2024)**, I use simulations to investigate how these effects influence the conversion from a measured lag to a physical disk size.

In **Su et al. (2024)**, we show that stochastic variability alone can produce changing lags without changing the underlying model parameters. Both disk thermal fluctuations and reprocessing by the disk and broad-line-region clouds generate campaign-to-campaign lag variations. Thermal fluctuations predict larger variations and a positive correlation between lag and variability amplitude, providing tests of the two scenarios.


~~~
<figure class="research-figure research-pair">
<div class="research-panels">
<a href="/assets/research/earlier-work/thermal-simulation.pdf" aria-label="Open figure PDF"><img src="/assets/research/earlier-work/thermal-simulation.png" alt="Lag–wavelength relations from 200 ideal simulations of thermal disk fluctuations, showing substantial realization-to-realization scatter." width="1600" height="1548" loading="lazy"></a>
<a href="/assets/research/earlier-work/reprocessing-simulation.pdf" aria-label="Open figure PDF"><img src="/assets/research/earlier-work/reprocessing-simulation.png" alt="Lag–wavelength relations from 200 ideal simulations of disk reprocessing with broad-line-region diffuse continuum emission, showing smaller scatter." width="1600" height="1548" loading="lazy"></a>
</div>
<figcaption>Random lag variations under ideal observing conditions. Thermal fluctuations (left) produce a larger scatter in the lag–wavelength relation than reprocessing with diffuse continuum emission (right), even without photometric noise. Click a panel to enlarge it or open the PDF.</figcaption>
</figure>
~~~

Averaging repeated campaigns can recover a stable mean lag for a given baseline, but this mean itself depends on campaign duration. Longer baselines produce larger mean lags, approaching saturation. Averaging AGNs with similar physical properties offers an alternative way to constrain the models.


~~~
<figure class="research-figure research-pair">
<div class="research-panels">
<a href="/assets/research/earlier-work/thermal-baseline.pdf" aria-label="Open figure PDF"><img src="/assets/research/earlier-work/thermal-baseline.png" alt="Mean lag–wavelength relations for thermal fluctuations with monitoring baselines of 1, 2, 6, and 10 years." width="1600" height="1413" loading="lazy"></a>
<a href="/assets/research/earlier-work/reprocessing-baseline.pdf" aria-label="Open figure PDF"><img src="/assets/research/earlier-work/reprocessing-baseline.png" alt="Mean lag–wavelength relations for reprocessing with diffuse continuum emission with monitoring baselines of 1, 2, 6, and 10 years." width="1600" height="1413" loading="lazy"></a>
</div>
<figcaption>Baseline dependence of the mean lag–wavelength relation for thermal fluctuations (left) and reprocessing with diffuse continuum emission (right). Longer monitoring baselines yield larger mean lags, which approach saturation. Click a panel to enlarge it or open the PDF.</figcaption>
</figure>
~~~

~~~<div class="research-reference"><p class="reference-label">Reference</p>~~~

**Su et al. (2024), *Could the Interband Lag of Active Galactic Nucleus Vary Randomly?*, ApJ, 976, 155.**

[Journal](https://doi.org/10.3847/1538-4357/ad86bc) · [arXiv](https://arxiv.org/abs/2410.10100)

~~~</div>~~~



~~~</section>~~~

[All research projects](/research/)
