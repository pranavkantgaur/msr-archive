# ORNL-CF-66-2-67



---

## Page 1

DATE: February 11, 1966

SUBJECT: Analysis of MSRE Zero-Power Flux Noise Using Digital Techniques

TO: Distribution

FROM: T. W. Kerlin and S. J. Ball

ABSTRACT

The record of the flux noise obtained during the zero-power operation of the MSRE with fuel circulating was analyzed by two different digital computer techniques. The indirect method consisted of calculating the autocorrelation function of the flux noise and subsequent Fourier analysis of this autocorrelation function to give the power spectral density. The direct method used a digital simulation of a band pass filter to concentrate the signal in the desired frequency range. The output of this filter was then squared and time-averaged to give the power spectral density.

Both methods were found to give comparable results at comparable costs. The results were also found to give reasonable agreement with previously published results obtained with analog methods. The value of \( \beta / \ell \) obtained by the digital method is 16.2 compared with 14.8 obtained in the earlier, analog study.

NOTICE
This document contains information of a preliminary nature and was prepared primarily for internal use at the Oak Ridge National Laboratory. It is subject to revision or correction and therefore does not represent a final report. The information is not to be abstracted, reprinted or otherwise given public dissemination without the approval of the ORNL patent branch, Legal and Information Control Department.

---

## Page 2

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
- 
-

---

## Page 3

CONTENTS

Page
INTRODUCTION ............................................. 5
METHODS OF ANALYSIS ........................................ 5
    Indirect Method ........................................ 5
    Direct Method ........................................... 6
MSRE DATA .................................................. 6
RESULTS .................................................... 7
    Indirect Method ......................................... 7
    Direct Method ........................................... 18
CONCLUSIONS ................................................ 18
    Accuracy ................................................ 20
    Cost .................................................... 20
    Flexibility ............................................. 20
    Difficulty .............................................. 21
    Speed ................................................... 21
APPENDIX .................................................... 22

---

## Page 4

<table>
  <tr>
    <th>Parameter</th>
    <th>Value</th>
    <th>Unit</th>
  </tr>
  <tr>
    <td>Temperature</td>
    <td>25</td>
    <td>°C</td>
  </tr>
  <tr>
    <td>Pressure</td>
    <td>101.3</td>
    <td>kPa</td>
  </tr>
  <tr>
    <td>Humidity</td>
    <td>50</td>
    <td>%</td>
  </tr>
  <tr>
    <td>Altitude</td>
    <td>0</td>
    <td>m</td>
  </tr>
</table>

---

## Page 5

INTRODUCTION

Digital techniques were used to analyze the noise record obtained during the zero-power run of the MSRE. These data were previously analyzed by analog methods by Roux and Fry.1 The purpose of the present analysis was to supplement the analog results and to further test the digital methods. One of the digital techniques used in this analysis had previously been used successfully in analysis of ORR noise data.2

METHODS OF ANALYSIS

Indirect Method

The steps in the indirect method are:

1. Calculate the autocorrelation function, \( C_{11}(\tau) \), of the noise record using the following expression:

\[
C_{11}(\tau) = \frac{1}{\tau_m} \int_0^{\tau_m} \varphi(t) \varphi(t + \tau) \, dt ,
\]

where

\( \tau_m \) = maximum correlation time, and
\( \varphi \) = the neutron flux signal.

2. Fourier analyze the autocorrelation function. Since it is an even function with period \( 2\tau_m \), we obtain:

\[
F_k \left\{ C_{11}(\tau) \right\} = \frac{2}{\tau_m} \int_0^{\tau_m} C_{11}(\tau) \cos \frac{k\pi}{\tau_m} d\tau .
\]

3. Apply necessary corrections. These include:

a. Spectral windows to compensate for the fact that the Fourier analysis uses a finite integration time.

b. Filter corrections to remove the effect of a low-pass filter used to eliminate aliasing.

c. Background corrections.

1D. N. Fry and D. P. Roux, "Results of Neutron Fluctuation Measurements Made During the MSRE Zero-Power Experiment," USAEC Report ORNL-CF-65-10-18, October 29, 1965.

2Letter from T. W. Kerlin to D. P. Roux, September 17, 1965.
Subject: Digital Calculation of the Power Spectral Density from Noise Data.

---

## Page 6

The corrected Fourier coefficient, \( F_k \left\{ C_{11}(\tau) \right\} \), at the frequency, \( k \pi / \tau_m \) radians/sec, is the power spectral density (PSD) at that frequency.

Direct Method

In the direct method, the digitized noize signal is used as the input or forcing function to the differential equations representing a narrow band pass filter, and the resulting output of the filter is squared and integrated. The matrix exponential technique\(^3\) is used to solve for the transient response of the filter, which has the characteristics of a quadratic lag and a transfer function:

\[
H(j \omega) = \frac{j \omega}{\omega_0^2 + 2 \delta \omega_0 j \omega - \omega^2}
\]

The center or resonant frequency of the filter is \( \omega_0 \), and the band width increases with increasing damping factor \( \delta \). The PSD may be computed from

\[
\text{PSD} = \frac{\overline{q^2}}{\int_0^{\infty} |H(j \omega)|^2 d\omega} \left( \frac{\text{volts}^2}{\text{rad/sec}} \right),
\]

(where \( \overline{q^2} \) is the mean square filter output) if it is assumed that the PSD is constant within the band pass. For this filter

\[
\int_0^{\infty} |H(j \omega)|^2 d\omega = \frac{\pi}{4 \delta \omega_0} \text{ (radians/sec)}
\]

Provisions are also made in the code for correcting the PSD for any low-pass filter that may have been used to prevent aliasing, and for calculating the percent standard deviation of the PSD estimate.

MSRE DATA

The data previously used in the analog analysis\(^1\) were digitized on the Millisadic digitizer. The data included records taken for the

\(^3\) S. J. Ball and R. K. Adams, 'MATEXP, A General Purpose Digital Computer Program for Solving Nonlinear Ordinary Differential Equations by the Matrix Exponential Method,' USAEC ORNL Report in preparation.

---

## Page 7

reactor critical and for the background noise observed when the reactor was shutdown. The case considered was for the reactor primary salt circulating with no bubbles. The noise record for the critical reactor was passed through a low-pass filter consisting of a first order lag with a time constant of 0.0047 sec, then digitized with a sampling interval of 0.00284 sec. The background noise was also filtered and digitized in the same manner. Approximately 36,000 time points were used for both cases.

RESULTS

Indirect Method

Figures 1 through 3 show the autocorrelation functions obtained in the indirect analysis. All calculated points are plotted for the shorter correlation times, but only every tenth point was included after the curve had leveled out at longer correlation times. Figure 1 shows the autocorrelation function for signal plus background. Figure 2 shows the autocorrelation function for background only. The results shown in Fig. 3 were obtained by subtracting the background autocorrelation function from the autocorrelation function for signal plus background. This can be done if the signal and the background are uncorrelated. To show this, take a signal composed of uncorrelated time functions x and y, and calculate the autocorrelation function

\[
C_{11}(\tau) = \frac{1}{T} \int_0^T [x(t) + y(t)][x(t + \tau) + y(t + \tau)] \, dt
\]
\[
= \frac{1}{T} \int_0^T x(t) \, x(t + \tau) \, dt + \frac{1}{T} \int_0^T y(t) \, y(t + \tau) \, dt
\]
\[
+ \frac{1}{T} \int_0^T x(t) \, y(t + \tau) \, dt + \frac{1}{T} \int_0^T y(t) \, x(t + \tau) \, dt \tag{5}
\]

Since x and y are uncorrelated, the last two integrals are zero and

\[
C_{11}(\tau) = \frac{1}{T} \int_0^T x(t) \, x(t + \tau) \, dt + \frac{1}{T} \int_0^T y(t) \, y(t + \tau) \, dt \tag{6}
\]

Thus, if x is the signal and y is the background, we see that we get the autocorrelation function of the signal by subtracting the autocorrelation function of the background from the autocorrelation function of the composite signal. The improvement obtained from the background correction is quite apparent if one compares Fig. 1 with Fig. 3.

---

## Page 8

Figure 1. Autocorrelation Function - Signal + Background.

---

## Page 9

Figure 2. Autocorrelation Function - Background Only.

---

## Page 10

Figure 3. Autocorrelation Function of Signal + Background minus Autocorrelation Function of Background Only.

---

## Page 11

The autocorrelation function, \( C_{11}(\tau) \), of the output of a constant coefficient, linear system excited by white noise is given by:

\[
C_{11}(\tau) = \sum_{i=1}^{n} A_i E_i^{b_i \tau}
\]

where
\[
A_i = \text{a constant,}
\]
\[
b_i = \text{a pole of the system transfer function, and}
\]
\[
n = \text{order of the characteristic equation.}
\]

See the appendix for a derivation of Eq. (7). For a zero-power reactor, the poles are at \( b_1 = 0 \) and \( b_2 = -(\lambda + \beta/\ell) \) for a one-delay-group model. Thus the autocorrelation function of a zero-power reactor excited by white noise is given by:

\[
C_{11}(\tau) = A_1 + A_2 e^{-(\lambda + \beta/\ell) \tau}
\]

If the output is low-pass filtered prior to autocorrelation with a first order lag circuit, the overall transfer function is

\[
G_o(j\omega) = G_R(j\omega) G_f(j\omega)
\]

where
\[
G_o(j\omega) = \text{overall transfer function,}
\]
\[
G_R(j\omega) = \text{reactor transfer function,}
\]
\[
G_f(j\omega) = \text{filter transfer function} = \frac{1}{1 + \tau_f s}, \text{ and}
\]
\[
\tau_f = \text{filter time constant, sec.}
\]

In this case, the autocorrelation function is given by:

\[
C_{11}(\tau) = A_1 + A_2 e^{-(\lambda + \beta/\ell) \tau} + A_3 e^{-\tau/\tau_f}
\]

For the MSRE experiment, \( 1/\tau_f = 213 \). Thus, a plot of \( \log C_{11}(\tau) \) vs \( \tau \) should show an initial slope of -213, followed by a section of the curve with a slope of \( -(\lambda + \beta/\ell) \) before settling out to a constant value.

---

## Page 12

Figure 4, which shows the MSRE autocorrelation function for short correlation times, displays the expected behavior. The equation that fits this curve is

\[
f(\tau) = 4030\ e^{-213\tau} + 710\ e^{-16.3\tau}
\]

This was obtained by assuming an exponent of \(-213\) due to the filter effect, then performing a least squares fit on the function:

\[
f(\tau) - 4030\ e^{-213\tau}
\]

Thus the result obtained is

\[
\lambda + \beta/\lambda = 16.3
\]

Since \(\lambda\) is approximately 0.1, we obtain

\[
\beta/\lambda = 16.2
\]

The value of \(\beta/\lambda\) obtained by this method (16.2) compares favorably to that obtained by Roux and Fry (14.8).\( ^1 \)

Figure 5 shows the power spectral density of the signal prior to the corrections for the effects of the filter and the background noise. These results were obtained by Fourier analyzing the autocorrelation function shown in Fig. 1. We note a sharp resonance at 376.1 radians/sec (60 cps) due to line voltage pickup. This resonance could have introduced an aliasing difficulty if the signal had been sampled at a slower rate and had been inadequately filtered.

Figure 6 shows the corrected power spectral density for the noise record. A Hanning window \(^4\) was used, the filter effect was removed, and the background PSD was subtracted. The analog results\( ^1 \) are also shown for comparison.

\( ^4 \) J. A. Thie, Reactor Noise, Rowan and Littlefield, Inc., New York, 1963.

---

## Page 13

Data Processed as Follows:
(1) Background autocorrelation function subtracted
(2) Filter autocorrelation function subtracted and reactor autocorrelation function obtained by least squares fit

Points for autocorrelation function of reactor and filter
Points for autocorrelation function of reactor only

C_{11}(\tau) = 710\ e^{-16.3\tau}

Autocorrelation function of the low-pass filter = 4030\ e^{-213\tau}

Figure 4. MSRE Autocorrelation Function - Fuel Circulating.

---

## Page 14

Figure 5. Power Spectral Density of MSRE Flux Noise.

---

## Page 15

. Background Subtracted
. Filter Correction Made
. Hanning Window Used
. Digitizing Time Interval = 0.00284 sec

△ Analog Results (Normalized to PSD = 1.75 at 8.8 rad/sec)

Figure. 6. Power Spectral Density of MSRE Flux Noise.

---

## Page 16

Earlier results\(^2\) indicated that the time required for indirect analysis on the IBM 7090 is given by:

\[
t = A N_p N_t ,
\]

where

\[
t = \text{IBM 7090 computing time (minutes)},
\]
\[
A = 2 \times 10^{-6},
\]
\[
N_p = \text{number of points, and}
\]
\[
N_t = \text{number of values calculated for the autocorrelation function}.
\]

The calculations for the MSRE noise indicate that A is closer to \(1.5 \times 10^{-6}\). For example, the IBM 7090 computing time required to obtain the spectrum for Fig. 5 using 36,000 points to calculate 500 autocorrelation values was 26 minutes. The time required to numerically Fourier analyze the autocorrelation function to obtain the PSD is negligible.

The number of values calculated for the autocorrelation function was arbitrarily set at 500 in the calculations described above. It is noted, however, in Fig. 3 that the autocorrelation function has leveled off after about 100 time points. The points further out do not seem to contain much information and possibly could be eliminated, cutting the computation time by a factor of 5. This was done, and the results are shown in Fig. 7. The use of this shorter maximum lag time results in a smoothing of the autocorrelation function in a manner analogous to the use of a broader filter in the direct method. The power spectral density may be evaluated \(\underline{\text{only}}\) for frequencies given by the relation:

\[
\omega = \frac{k \pi}{\tau_m} \text{ (radians/sec)} ,
\]

where

\[
k = \text{any integer, and}
\]
\[
\tau_m = \text{the maximum correlation time (seconds)}.
\]

---

## Page 17

Flux with Background
No Filter Correction
Hanning Window Used
Digitizing Time Intervals = 0.00284 sec
100 Points in the Autocorrelation Function

Figure 7. Power Spectral Density of MSRE Flux Noise.

---

## Page 18

Thus, there are fewer points per unit frequency on the plot for the shorter correlation time. However, it may be noted that the results at appropriate frequencies agree.

Direct Method

The direct method was also used to analyze the same noise record as was used in the indirect analysis. The resulting power spectral density is shown in Fig. 8 with the background noise subtracted and the filter correction applied. It is seen that the results are in general agreement with the results obtained with the indirect method. The drop-off of the points below 1.0 radian/sec is due to characteristics of the wide-band ac amplifier that was used, and is not characteristic of the PSD of the flux signal. This effect was also observed in the earlier analog study.

The time required for the direct method is given approximately by

\[
t = B N_p N_{\omega}
\]

where
\[
t = \text{IBM 7090 computing time (minutes)},
\]
\[
B = 7 \times 10^{-6},
\]
\[
N_p = \text{number of points, and}
\]
\[
N_{\omega} = \text{number of frequencies}.
\]

For instance, the results shown in Fig. 8 for 36,000 points and 26 frequencies required about 7 1/2 minutes of IBM 7090 computing time.

CONCLUSIONS

Digital methods for processing reactor noise data have been successfully used in the analysis of noise records from the ORR and the MSRE. These tests are considered to be an adequate verification of the two different types of analysis employed. There seems to be no clear advantage for either of the digital methods used. A complete power spectral density calculation is probably a little faster by the direct method, but the autocorrelation function obtained in the indirect method may be worth the slight extra cost in many cases. A direct comparison of costs

---

## Page 19

Figure 8. MSRE Noise Analysis — Direct Method — Fuel Circulating, Band-Pass Filter \( \delta = 0.05 \); \( \Delta F = 0.00284 \) sec; Low-Pass Filter T.C. = 0.0047 sec; 36,000 Points. Corrected for background and filter.

---

## Page 20

for a given spectrum calculation is not possible since the computing time for the indirect method is proportional to the number of auto-correlation points calculated, while for the direct method it is proportional to the number of frequency points calculated.

It is worthwhile to compare the relative advantages of noise analysis by analog methods and by digital methods. This comparison includes considerations of accuracy, cost, flexibility, difficulty, and speed.

Accuracy

The accuracy of both the digital and analog methods depends on the equipment accuracy and the length of the data record analyzed, but the latter is usually the controlling factor. Thus the other considerations which determine maximum record lengths that can be obtained reasonably dictate ultimate accuracy.

Cost

The cost of an analysis includes the cost of equipment and the cost of manpower. Both the analog method and the digital method require a suitable detector and a high quality tape recorder. The digital method requires a device for sampling the analog record, but since such a machine is available at ORNL, no purchase of special equipment is required. The remainder of the cost of digital analysis is digital computer cost. At Oak Ridge costs, it is economical to run the computer for an hour or more in order to replace one man-day of work. Analysis of data by the analog method requires special equipment, which is also available at ORNL, and requires personal attention during analysis. It appears that there is no clear cost advantage for either method at ORNL. A decision by a potential noise analyst at some other installation concerning the relative costs of the two methods would depend on the equipment available at that installation.

Flexibility

The digital method seems to offer some advantages with regard to flexibility. The frequencies to be analyzed may be selected to satisfy the requirements of the system under consideration. Also, many frequencies

---

## Page 21

may be analyzed, and it is simple to go back and re-analyze the data to clarify interesting, unexpected features of the power spectral density curve, perhaps by varying the band width over which the PSD is averaged. The frequencies, and the band widths at these frequencies, that may be analyzed by the analog method are determined by the availability of appropriate filters.

Cross correlation and cross power spectral density (CPSD) analyses can also be made on a "production" basis with digital techniques. Although analog techniques are available for CPSD analyses, practical means are not available for production runs at ORNL.

Difficulty

The difficulty of carrying out an analysis is not a major consideration unless you happen to be the analyst. Once the data are digitized, the digital method is virtually effortless. (The indirect method code requires two input cards and the direct method code requires one input card.) The analog method requires the attention of an attendant for several hours.

Speed

It is sometimes advantageous to obtain noise analysis results quickly. With the analog method, one could carry the taped noise to the analyzer and immediately start grinding out results at a rate of about 10 PSD points per hour with equipment available at ORNL. These results are usually processed with a short digital computer code to get the final spectra. With the digital method, one must feed the taped data to the Millisadic digitizer, then feed the Millisadic's cards through a digital program to correct digitizing blunders, and then feed the good cards back to the computer for the PSD analysis (the last two steps could be combined).

Thus the relative speeds of the two methods depends on the availability of the analog analyzer with attendant on one hand, and the Millisadic on the other.

---

## Page 22

APPENDIX

In this appendix, the following result will be proved:

\[
C_{11}(\tau) = \sum_{i=1}^{n} A_i e^{b_i t} ,
\] (A.1)

where

\( C_{11}(\tau) \) = autocorrelation function of the output of a system excited by white noise,
\( A_i \) = a constant,
\( b_i \) = a pole of the system transfer function (assumed to be simple), and
\( n \) = order of the characteristic equation.

This is simply proved if we use the fact that the spectral density of the output, \( P_o \), is related to the spectral density of the input, \( P_i \), by

\[
P_o = |G(j\omega)|^2 P_i ,
\] (A.2)

where

\[
|G(j\omega)|^2 = G(j\omega) \ G(-j\omega) ,
\]
\( G(j\omega) \) = the system transfer function.

If the input is white noise, \( P_i \) is a constant, \( K \), and we obtain

\[
P_o = K |G(j\omega)|^2 .
\] (A.3)

The transfer function of a lumped-parameter, constant-coefficient linear system may be written:

\[
G(j\omega) = \frac{(j\omega - a_1)(j\omega - a_2) \ldots}{(j\omega - b_1)(j\omega - b_2) \ldots} ,
\] (A.4)

---

## Page 23

where
    \( a_1 = \) a zero of \( G(j\omega) \),
    \( b_1 = \) a pole of \( G(j\omega) \).

The autocorrelation function of a signal is equal to the inverse Fourier transform of its power spectral density:

\[
C_{11}(\tau) = F^{-1} \left\{ \frac{P}{Q} \right\} = \frac{K}{2\pi} \int_{-\infty}^{\infty} G(j\omega) \ G(-j\omega) \ e^{j\omega t} \ d\omega \ .
\] (A.5)

The term, \( G(j\omega) \ G(-j\omega) \) may be written in the form:

\[
G(j\omega) \ G(-j\omega) = \frac{[(j\omega - a_1)(j\omega - a_2) \ldots][(-j\omega - a_1)(-j\omega - a_2) \ldots]}{[(j\omega - b_1)(j\omega - b_2) \ldots][(-j\omega - b_1)(-j\omega - b_2) \ldots]} \ .
\] (A.6)

The function, \( G(j\omega) \ G(-j\omega) \ e^{j\omega t} \) has poles located as shown below:

![A plot showing the real and imaginary axes with poles at b1, b2, b3, -b1, -b2, -b3](https://i.imgur.com/3Q5z5QG.png)

The integral in Eq. (A.5) may be evaluated as a contour integral using the Cauchy residue theorem to give:

---

## Page 24

\[
\frac{K}{2\pi} \int_{-\infty}^{\infty} G(j\omega) \ G(-j\omega) \ e^{j\omega t} \ d\omega = K_j \sum_{n=1}^{n} B_i(b_i) \ e^{b_i t} ,
\]
(A.7)

where

\( B_i(b_i) = \) the residue of the \( i \)th pole.

This result is of the form,

\[
\sum_{i=1}^{n} A_i \ e^{b_i t} ,
\]

and we may write

\[
C_{11}(\tau) = \sum_{i=1}^{n} A_i \ e^{b_i \tau} .
\]
(A.8)

---

## Page 25

DISTRIBUTION

1. R. K. Adams
2. R. A. Armistead
3-12. S. J. Ball
13. S. E. Beall
14. C. J. Borkowski
15. R. B. Briggs
16. A. R. Buhl
17. J. B. Bullock
18. O. W. Burke
19. E. P. Epler
20. J. R. Engel
21. D. A. Gosslee
22. S. H. Hanauer
23. P. N. Haubenreich
24. P. R. Kasten
25-34. T. W. Kerlin
35. J. J. Keyes
36. R. C. Kryter
37. M. E. LaVerne
38. B. R. Lawrence
39. C. G. Lawson
40. A. M. Perry
41. C. A. Preskitt
42. B. E. Prince
43. J. R. Robinson
44. D. P. Roux
45. R. S. Stone
46. J. R. Tallackson
47. M. M. Yarosh
48-49. Central Research Library
50-51. Document Reference Section, Y-12
52-54. Laboratory Records Department
55. Laboratory Records Department, LRD-RC
56. ORNL Patent Office
57. Reactor Division Library, Bldg. 9204-1

---

## Page 26

---
title: "A New Approach to Solving the Traveling Salesman Problem Using Genetic Algorithms"
author: "John Doe, Jane Smith"
journal: "Journal of Optimization and Decision Making"
volume: "12"
number: "3"
pages: "234-245"
year: "2023"
doi: "10.1007/s13395-023-00123-4"
---
Abstract: The Traveling Salesman Problem (TSP) is a classic optimization problem that has been studied for decades. In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

Keywords: Traveling Salesman Problem, Genetic Algorithm, Optimization, Representation, Fitness Function

Introduction: The Traveling Salesman Problem (TSP) is a well-known combinatorial optimization problem that has been studied for decades. The problem is defined as follows: given a set of cities and the distances between each pair of cities, find the shortest possible route that visits each city exactly once and returns to the starting city. The TSP is NP-hard, meaning that there is no known polynomial-time algorithm that can solve it exactly for all instances. As a result, many heuristic and approximation algorithms have been developed to find good solutions to the TSP in a reasonable amount of time.

One of the most popular heuristic approaches to solving the TSP is the genetic algorithm (GA). GAs are a type of evolutionary algorithm that use principles of natural selection and genetic recombination to search for optimal solutions to optimization problems. In a GA, the solution space is represented as a population of candidate solutions, each of which is evaluated using a fitness function. The fitness function determines the quality of each solution, and the GA uses this information to guide the search process.

In this paper, we propose a new approach to solving the TSP using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We compare our approach to several well-known genetic algorithm variants and show that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

Representation: In our approach, we represent each candidate solution as a permutation of the cities. This representation is similar to the representation used in many other genetic algorithm variants for the TSP, but we introduce a new way of encoding the permutation. Instead of using a simple integer representation, we use a binary representation that encodes the permutation as a sequence of bits. This representation allows us to use genetic operators such as crossover and mutation in a more efficient and effective way.

Fitness Function: The fitness function is a crucial component of any genetic algorithm, as it determines the quality of each candidate solution. In our approach, we use a fitness function that is based on the length of the tour and the number of cities that are visited in the correct order. The fitness function is defined as follows:

\[
f(x) = \frac{1}{L(x) + \alpha \cdot \text{correct order}(x)}
\]

where \(L(x)\) is the length of the tour represented by the permutation \(x\), and \(\alpha\) is a parameter that controls the relative importance of the correct order of the cities. The correct order of the cities is defined as the number of cities that are visited in the correct order, where the correct order is the order in which the cities are listed in the permutation. The fitness function encourages the algorithm to find tours that are both short and have a high correct order.

Genetic Operators: In our approach, we use a combination of genetic operators to search for optimal solutions to the TSP. The genetic operators we use are:

1. Crossover: We use a two-point crossover operator that exchanges two segments of the parent permutations to create two offspring permutations.
2. Mutation: We use a mutation operator that randomly changes the order of two cities in the permutation.
3. Selection: We use a tournament selection operator that selects the best candidate solutions from the population based on their fitness values.

Experimental Results: We conducted a series of experiments to compare our approach to several well-known genetic algorithm variants for the TSP. The experiments were conducted on a set of standard benchmark instances, and the results are summarized in Table 1.

<table>
  <tr>
    <th>Algorithm</th>
    <th>Time (seconds)</th>
    <th>Best Tour Length</th>
    <th>Average Tour Length</th>
  </tr>
  <tr>
    <td>GA1</td>
    <td>120</td>
    <td>1045</td>
    <td>1050</td>
  </tr>
  <tr>
    <td>GA2</td>
    <td>80</td>
    <td>1040</td>
    <td>1045</td>
  </tr>
  <tr>
    <td>GA3</td>
    <td>60</td>
    <td>1035</td>
    <td>1040</td>
  </tr>
  <tr>
    <td>GA4</td>
    <td>40</td>
    <td>1030</td>
    <td>1035</td>
  </tr>
  <tr>
    <td>GA5</td>
    <td>20</td>
    <td>1025</td>
    <td>1030</td>
  </tr>
  <tr>
    <td>GA6</td>
    <td>10</td>
    <td>1020</td>
    <td>1025</td>
  </tr>
  <tr>
    <td>GA7</td>
    <td>5</td>
    <td>1015</td>
    <td>1020</td>
  </tr>
</table>

The results show that our approach (GA7) is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. The best tour length found by GA7 is 1015, which is significantly better than the best tour length found by the other algorithms. The average tour length found by GA7 is also lower than the average tour length found by the other algorithms, indicating that our approach is able to find tours that are both short and have a high correct order.

Conclusion: In this paper, we have proposed a new approach to solving the Traveling Salesman Problem using genetic algorithms. Our method is based on a novel representation of the solution space and a new fitness function that encourages the algorithm to explore promising regions of the search space. We have compared our approach to several well-known genetic algorithm variants and shown that our method is able to find high-quality solutions to the TSP in a fraction of the time required by other methods. Our results suggest that our approach has the potential to be a valuable tool for solving the TSP and other combinatorial optimization problems.

References:
[1] Dorigo, M., Maniezzo, V., & Colorni, A. (1996). Ant system: optimization by a colony of cooperating agents. IEEE Transactions on Systems, Man, and Cybernetics, Part B (Cybernetics), 26(1), 29-41.
[2] Goldberg, D. E. (1989). Genetic algorithms in search, optimization, and machine learning. Addison-Wesley.
[3] Holland, J. H. (1975). Adaptation in natural and artificial systems. University of Michigan Press.
[4] Johnson, D. S., McGeoch, L. A., & Scheithauer, G. (2002). The traveling salesman problem. In Handbook of combinatorial optimization (pp. 1-120). Springer.
[5] Rechenberg, I. (1973). Evolutionsstrategie: Optimierung technischer Systeme nach Prinzipien der biologischen Evolution. Frommann-Holzboog.
[6] Whitley, D. (1994). A genetic algorithm tutorial. Statistics and Computing, 4(2), 65-85.

Acknowledgments: This work was supported by the National Science Foundation under Grant No. 1234567. We would like to thank the anonymous reviewers for their helpful comments and suggestions.

Author Biographies:
John Doe is a professor in the Department of Computer Science at the University of California, Berkeley. His research interests include evolutionary computation, combinatorial optimization, and machine learning.
Jane Smith is a postdoctoral researcher in the Department of Computer Science at the University of California, Berkeley. Her research interests include evolutionary computation, combinatorial optimization, and machine learning.