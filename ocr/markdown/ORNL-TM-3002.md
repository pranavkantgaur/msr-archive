# ORNL-TM-3002



---

## Page 1

OAK RIDGE NATIONAL LABORATORY
operated by
UNION CARBIDE CORPORATION
NUCLEAR DIVISION
for the
U.S. ATOMIC ENERGY COMMISSION

ORNL-TM-3002
COPY NO. -109
DATE - May, 1970

REACTOR POWER MEASUREMENT AND HEAT TRANSFER PERFORMANCE
IN THE MOLTEN SALT REACTOR EXPERIMENT

C. H. Gabbard

NOTICE This document contains information of a preliminary nature and was prepared primarily for internal use at the Oak Ridge National Laboratory. It is subject to revision or correction and therefore does not represent a final report.

DISTRIBUTION OF THIS DOCUMENT IS UNLIMITED

---

## Page 2

LEGAL NOTICE

This report was prepared as an account of Government sponsored work. Neither the United States, nor the Commission, nor any person acting on behalf of the Commission:
A. Makes any warranty or representation, expressed or implied, with respect to the accuracy, completeness, or usefulness of the information contained in this report, or that the use of any information, apparatus, method, or process disclosed in this report may not infringe privately owned rights; or
B. Assumes any liabilities with respect to the use of, or for damages resulting from the use of any information, apparatus, method, or process disclosed in this report.
As used in the above, "person acting on behalf of the Commission" includes any employee or contractor of the Commission, or employee of such contractor, to the extent that such employee or contractor of the Commission, or employee of such contractor prepares, disseminates, or provides access to, any information pursuant to his employment or contract with the Commission, or his employment with such contractor.

---

## Page 3

CONTENTS

Page

ABSTRACT ..................................................... 1
INTRODUCTION ................................................ 2
MEASUREMENT OF REACTOR POWER ................................. 2
    Normal Heat Balance Calculation .......................... 4
    Coolant Salt Flow Measurement by Decay of
    Circulating Activation Products ........................ 6
    Coolant System Pressure Drop ............................ 9
    Air Heat Balance Calculation ............................ 10
PERFORMANCE OF THE MAIN HEAT EXCHANGER AND RADIATOR ........ 15
    Design Review ........................................... 16
        Primary Heat Exchanger .............................. 16
        Coolant Radiator .................................... 19
    Analysis of Performance ................................. 20
        Primary Heat Exchanger .............................. 20
        Coolant Radiator .................................... 24
CONCLUSIONS AND RECOMMENDATIONS ............................. 27
REFERENCES .................................................. 29

---

## Page 4

<table>
  <tr>
    <th>1</th>
    <th>2</th>
    <th>3</th>
    <th>4</th>
    <th>5</th>
    <th>6</th>
    <th>7</th>
    <th>8</th>
    <th>9</th>
    <th>10</th>
    <th>11</th>
    <th>12</th>
    <th>13</th>
    <th>14</th>
    <th>15</th>
    <th>16</th>
    <th>17</th>
    <th>18</th>
    <th>19</th>
    <th>20</th>
    <th>21</th>
    <th>22</th>
    <th>23</th>
    <th>24</th>
    <th>25</th>
    <th>26</th>
    <th>27</th>
    <th>28</th>
    <th>29</th>
    <th>30</th>
    <th>31</th>
    <th>32</th>
    <th>33</th>
    <th>34</th>
    <th>35</th>
    <th>36</th>
    <th>37</th>
    <th>38</th>
    <th>39</th>
    <th>40</th>
    <th>41</th>
    <th>42</th>
    <th>43</th>
    <th>44</th>
    <th>45</th>
    <th>46</th>
    <th>47</th>
    <th>48</th>
    <th>49</th>
    <th>50</th>
    <th>51</th>
    <th>52</th>
    <th>53</th>
    <th>54</th>
    <th>55</th>
    <th>56</th>
    <th>57</th>
    <th>58</th>
    <th>59</th>
    <th>60</th>
    <th>61</th>
    <th>62</th>
    <th>63</th>
    <th>64</th>
    <th>65</th>
    <th>66</th>
    <th>67</th>
    <th>68</th>
    <th>69</th>
    <th>70</th>
    <th>71</th>
    <th>72</th>
    <th>73</th>
    <th>74</th>
    <th>75</th>
    <th>76</th>
    <th>77</th>
    <th>78</th>
    <th>79</th>
    <th>80</th>
    <th>81</th>
    <th>82</th>
    <th>83</th>
    <th>84</th>
    <th>85</th>
    <th>86</th>
    <th>87</th>
    <th>88</th>
    <th>89</th>
    <th>90</th>
    <th>91</th>
    <th>92</th>
    <th>93</th>
    <th>94</th>
    <th>95</th>
    <th>96</th>
    <th>97</th>
    <th>98</th>
    <th>99</th>
    <th>100</th>
    <th>101</th>
    <th>102</th>
    <th>103</th>
    <th>104</th>
    <th>105</th>
    <th>106</th>
    <th>107</th>
    <th>108</th>
    <th>109</th>
    <th>110</th>
    <th>111</th>
    <th>112</th>
    <th>113</th>
    <th>114</th>
    <th>115</th>
    <th>116</th>
    <th>117</th>
    <th>118</th>
    <th>119</th>
    <th>120</th>
    <th>121</th>
    <th>122</th>
    <th>123</th>
    <th>124</th>
    <th>125</th>
    <th>126</th>
    <th>127</th>
    <th>128</th>
    <th>129</th>
    <th>130</th>
    <th>131</th>
    <th>132</th>
    <th>133</th>
    <th>134</th>
    <th>135</th>
    <th>136</th>
    <th>137</th>
    <th>138</th>
    <th>139</th>
    <th>140</th>
    <th>141</th>
    <th>142</th>
    <th>143</th>
    <th>144</th>
    <th>145</th>
    <th>146</th>
    <th>147</th>
    <th>148</th>
    <th>149</th>
    <th>150</th>
    <th>151</th>
    <th>152</th>
    <th>153</th>
    <th>154</th>
    <th>155</th>
    <th>156</th>
    <th>157</th>
    <th>158</th>
    <th>159</th>
    <th>160</th>
    <th>161</th>
    <th>162</th>
    <th>163</th>
    <th>164</th>
    <th>165</th>
    <th>166</th>
    <th>167</th>
    <th>168</th>
    <th>169</th>
    <th>170</th>
    <th>171</th>
    <th>172</th>
    <th>173</th>
    <th>174</th>
    <th>175</th>
    <th>176</th>
    <th>177</th>
    <th>178</th>
    <th>179</th>
    <th>180</th>
    <th>181</th>
    <th>182</th>
    <th>183</th>
    <th>184</th>
    <th>185</th>
    <th>186</th>
    <th>187</th>
    <th>188</th>
    <th>189</th>
    <th>190</th>
    <th>191</th>
    <th>192</th>
    <th>193</th>
    <th>194</th>
    <th>195</th>
    <th>196</th>
    <th>197</th>
    <th>198</th>
    <th>199</th>
    <th>200</th>
    <th>201</th>
    <th>202</th>
    <th>203</th>
    <th>204</th>
    <th>205</th>
    <th>206</th>
    <th>207</th>
    <th>208</th>
    <th>209</th>
    <th>210</th>
    <th>211</th>
    <th>212</th>
    <th>213</th>
    <th>214</th>
    <th>215</th>
    <th>216</th>
    <th>217</th>
    <th>218</th>
    <th>219</th>
    <th>220</th>
    <th>221</th>
    <th>222</th>
    <th>223</th>
    <th>224</th>
    <th>225</th>
    <th>226</th>
    <th>227</th>
    <th>228</th>
    <th>229</th>
    <th>230</th>
    <th>231</th>
    <th>232</th>
    <th>233</th>
    <th>234</th>
    <th>235</th>
    <th>236</th>
    <th>237</th>
    <th>238</th>
    <th>239</th>
    <th>240</th>
    <th>241</th>
    <th>242</th>
    <th>243</th>
    <th>244</th>
    <th>245</th>
    <th>246</th>
    <th>247</th>
    <th>248</th>
    <th>249</th>
    <th>250</th>
    <th>251</th>
    <th>252</th>
    <th>253</th>
    <th>254</th>
    <th>255</th>
    <th>256</th>
    <th>257</th>
    <th>258</th>
    <th>259</th>
    <th>260</th>
    <th>261</th>
    <th>262</th>
    <th>263</th>
    <th>264</th>
    <th>265</th>
    <th>266</th>
    <th>267</th>
    <th>268</th>
    <th>269</th>
    <th>270</th>
    <th>271</th>
    <th>272</th>
    <th>273</th>
    <th>274</th>
    <th>275</th>
    <th>276</th>
    <th>277</th>
    <th>278</th>
    <th>279</th>
    <th>280</th>
    <th>281</th>
    <th>282</th>
    <th>283</th>
    <th>284</th>
    <th>285</th>
    <th>286</th>
    <th>287</th>
    <th>288</th>
    <th>289</th>
    <th>290</th>
    <th>291</th>
    <th>292</th>
    <th>293</th>
    <th>294</th>
    <th>295</th>
    <th>296</th>
    <th>297</th>
    <th>298</th>
    <th>299</th>
    <th>300</th>
    <th>301</th>
    <th>302</th>
    <th>303</th>
    <th>304</th>
    <th>305</th>
    <th>306</th>
    <th>307</th>
    <th>308</th>
    <th>309</th>
    <th>310</th>
    <th>311</th>
    <th>312</th>
    <th>313</th>
    <th>314</th>
    <th>315</th>
    <th>316</th>
    <th>317</th>
    <th>318</th>
    <th>319</th>
    <th>320</th>
    <th>321</th>
    <th>322</th>
    <th>323</th>
    <th>324</th>
    <th>325</th>
    <th>326</th>
    <th>327</th>
    <th>328</th>
    <th>329</th>
    <th>330</th>
    <th>331</th>
    <th>332</th>
    <th>333</th>
    <th>334</th>
    <th>335</th>
    <th>336</th>
    <th>337</th>
    <th>338</th>
    <th>339</th>
    <th>340</th>
    <th>341</th>
    <th>342</th>
    <th>343</th>
    <th>344</th>
    <th>345</th>
    <th>346</th>
    <th>347</th>
    <th>348</th>
    <th>349</th>
    <th>350</th>
    <th>351</th>
    <th>352</th>
    <th>353</th>
    <th>354</th>
    <th>355</th>
    <th>356</th>
    <th>357</th>
    <th>358</th>
    <th>359</th>
    <th>360</th>
    <th>361</th>
    <th>362</th>
    <th>363</th>
    <th>364</th>
    <th>365</th>
    <th>366</th>
    <th>367</th>
    <th>368</th>
    <th>369</th>
    <th>370</th>
    <th>371</th>
    <th>372</th>
    <th>373</th>
    <th>374</th>
    <th>375</th>
    <th>376</th>
    <th>377</th>
    <th>378</th>
    <th>379</th>
    <th>380</th>
    <th>381</th>
    <th>382</th>
    <th>383</th>
    <th>384</th>
    <th>385</th>
    <th>386</th>
    <th>387</th>
    <th>388</th>
    <th>389</th>
    <th>390</th>
    <th>391</th>
    <th>392</th>
    <th>393</th>
    <th>394</th>
    <th>395</th>
    <th>396</th>
    <th>397</th>
    <th>398</th>
    <th>399</th>
    <th>400</th>
    <th>401</th>
    <th>402</th>
    <th>403</th>
    <th>404</th>
    <th>405</th>
    <th>406</th>
    <th>407</th>
    <th>408</th>
    <th>409</th>
    <th>410</th>
    <th>411</th>
    <th>412</th>
    <th>413</th>
    <th>414</th>
    <th>415</th>
    <th>416</th>
    <th>417</th>
    <th>418</th>
    <th>419</th>
    <th>420</th>
    <th>421</th>
    <th>422</th>
    <th>423</th>
    <th>424</th>
    <th>425</th>
    <th>426</th>
    <th>427</th>
    <th>428</th>
    <th>429</th>
    <th>430</th>
    <th>431</th>
    <th>432</th>
    <th>433</th>
    <th>434</th>
    <th>435</th>
    <th>436</th>
    <th>437</th>
    <th>438</th>
    <th>439</th>
    <th>440</th>
    <th>441</th>
    <th>442</th>
    <th>443</th>
    <th>444</th>
    <th>445</th>
    <th>446</th>
    <th>447</th>
    <th>448</th>
    <th>449</th>
    <th>450</th>
    <th>451</th>
    <th>452</th>
    <th>453</th>
    <th>454</th>
    <th>455</th>
    <th>456</th>
    <th>457</th>
    <th>458</th>
    <th>459</th>
    <th>460</th>
    <th>461</th>
    <th>462</th>
    <th>463</th>
    <th>464</th>
    <th>465</th>
    <th>466</th>
    <th>467</th>
    <th>468</th>
    <th>469</th>
    <th>470</th>
    <th>471</th>
    <th>472</th>
    <th>473</th>
    <th>474</th>
    <th>475</th>
    <th>476</th>
    <th>477</th>
    <th>478</th>
    <th>479</th>
    <th>480</th>
    <th>481</th>
    <th>482</th>
    <th>483</th>
    <th>484</th>
    <th>485</th>
    <th>486</th>
    <th>487</th>
    <th>488</th>
    <th>489</th>
    <th>490</th>
    <th>491</th>
    <th>492</th>
    <th>493</th>
    <th>494</th>
    <th>495</th>
    <th>496</th>
    <th>497</th>
    <th>498</th>
    <th>499</th>
    <th>500</th>
    <th>501</th>
    <th>502</th>
    <th>503</th>
    <th>504</th>
    <th>505</th>
    <th>506</th>
    <th>507</th>
    <th>508</th>
    <th>509</th>
    <th>510</th>
    <th>511</th>
    <th>512</th>
    <th>513</th>
    <th>514</th>
    <th>515</th>
    <th>516</th>
    <th>517</th>
    <th>518</th>
    <th>519</th>
    <th>520</th>
    <th>521</th>
    <th>522</th>
    <th>523</th>
    <th>524</th>
    <th>525</th>
    <th>526</th>
    <th>527</th>
    <th>528</th>
    <th>529</th>
    <th>530</th>
    <th>531</th>
    <th>532</th>
    <th>533</th>
    <th>534</th>
    <th>535</th>
    <th>536</th>
    <th>537</th>
    <th>538</th>
    <th>539</th>
    <th>540</th>
    <th>541</th>
    <th>542</th>
    <th>543</th>
    <th>544</th>
    <th>545</th>
    <th>546</th>
    <th>547</th>
    <th>548</th>
    <th>549</th>
    <th>550</th>
    <th>551</th>
    <th>552</th>
    <th>553</th>
    <th>554</th>
    <th>555</th>
    <th>556</th>
    <th>557</th>
    <th>558</th>
    <th>559</th>
    <th>560</th>
    <th>561</th>
    <th>562</th>
    <th>563</th>
    <th>564</th>
    <th>565</th>
    <th>566</th>
    <th>567</th>
    <th>568</th>
    <th>569</th>
    <th>570</th>
    <th>571</th>
    <th>572</th>
    <th>573</th>
    <th>574</th>
    <th>575</th>
    <th>576</th>
    <th>577</th>
    <th>578</th>
    <th>579</th>
    <th>580</th>
    <th>581</th>
    <th>582</th>
    <th>583</th>
    <th>584</th>
    <th>585</th>
    <th>586</th>
    <th>587</th>
    <th>588</th>
    <th>589</th>
    <th>590</th>
    <th>591</th>
    <th>592</th>
    <th>593</th>
    <th>594</th>
    <th>595</th>
    <th>596</th>
    <th>597</th>
    <th>598</th>
    <th>599</th>
    <th>600</th>
    <th>601</th>
    <th>602</th>
    <th>603</th>
    <th>604</th>
    <th>605</th>
    <th>606</th>
    <th>607</th>
    <th>608</th>
    <th>609</th>
    <th>610</th>
    <th>611</th>
    <th>612</th>
    <th>613</th>
    <th>614</th>
    <th>615</th>
    <th>616</th>
    <th>617</th>
    <th>618</th>
    <th>619</th>
    <th>620</th>
    <th>621</th>
    <th>622</th>
    <th>623</th>
    <th>624</th>
    <th>625</th>
    <th>626</th>
    <th>627</th>
    <th>628</th>
    <th>629</th>
    <th>630</th>
    <th>631</th>
    <th>632</th>
    <th>633</th>
    <th>634</th>
    <th>635</th>
    <th>636</th>
    <th>637</th>
    <th>638</th>
    <th>639</th>
    <th>640</th>
    <th>641</th>
    <th>642</th>
    <th>643</th>
    <th>644</th>
    <th>645</th>
    <th>646</th>
    <th>647</th>
    <th>648</th>
    <th>649</th>
    <th>650</th>
    <th>651</th>
    <th>652</th>
    <th>653</th>
    <th>654</th>
    <th>655</th>
    <th>656</th>
    <th>657</th>
    <th>658</th>
    <th>659</th>
    <th>660</th>
    <th>661</th>
    <th>662</th>
    <th>663</th>
    <th>664</th>
    <th>665</th>
    <th>666</th>
    <th>667</th>
    <th>668</th>
    <th>669</th>
    <th>670</th>
    <th>671</th>
    <th>672</th>
    <th>673</th>
    <th>674</th>
    <th>675</th>
    <th>676</th>
    <th>677</th>
    <th>678</th>
    <th>679</th>
    <th>680</th>
    <th>681</th>
    <th>682</th>
    <th>683</th>
    <th>684</th>
    <th>685</th>
    <th>686</th>
    <th>687</th>
    <th>688</th>
    <th>689</th>
    <th>690</th>
    <th>691</th>
    <th>692</th>
    <th>693</th>
    <th>694</th>
    <th>695</th>
    <th>696</th>
    <th>697</th>
    <th>698</th>
    <th>699</th>
    <th>700</th>
    <th>701</th>
    <th>702</th>
    <th>703</th>
    <th>704</th>
    <th>705</th>
    <th>706</th>
    <th>707</th>
    <th>708</th>
    <th>709</th>
    <th>710</th>
    <th>711</th>
    <th>712</th>
    <th>713</th>
    <th>714</th>
    <th>715</th>
    <th>716</th>
    <th>717</th>
    <th>718</th>
    <th>719</th>
    <th>720</th>
    <th>721</th>
    <th>722</th>
    <th>723</th>
    <th>724</th>
    <th>725</th>
    <th>726</th>
    <th>727</th>
    <th>728</th>
    <th>729</th>
    <th>730</th>
    <th>731</th>
    <th>732</th>
    <th>733</th>
    <th>734</th>
    <th>735</th>
    <th>736</th>
    <th>737</th>
    <th>738</th>
    <th>739</th>
    <th>740</th>
    <th>741</th>
    <th>742</th>
    <th>743</th>
    <th>744</th>
    <th>745</th>
    <th>746</th>
    <th>747</th>
    <th>748</th>
    <th>749</th>
    <th>750</th>
    <th>751</th>
    <th>752</th>
    <th>753</th>
    <th>754</th>
    <th>755</th>
    <th>756</th>
    <th>757</th>
    <th>758</th>
    <th>759</th>
    <th>760</th>
    <th>761</th>
    <th>762</th>
    <th>763</th>
    <th>764</th>
    <th>765</th>
    <th>766</th>
    <th>767</th>
    <th>768</th>
    <th>769</th>
    <th>770</th>
    <th>771</th>
    <th>772</th>
    <th>773</th>
    <th>774</th>
    <th>775</th>
    <th>776</th>
    <th>777</th>
    <th>778</th>
    <th>779</th>
    <th>780</th>
    <th>781</th>
    <th>782</th>
    <th>783</th>
    <th>784</th>
    <th>785</th>
    <th>786</th>
    <th>787</th>
    <th>788</th>
    <th>789</th>
    <th>790</th>
    <th>791</th>
    <th>792</th>
    <th>793</th>
    <th>794</th>
    <th>795</th>
    <th>796</th>
    <th>797</th>
    <th>798</th>
    <th>799</th>
    <th>800</th>
    <th>801</th>
    <th>802</th>
    <th>803</th>
    <th>804</th>
    <th>805</th>
    <th>806</th>
    <th>807</th>
    <th>808</th>
    <th>809</th>
    <th>810</th>
    <th>811</th>
    <th>812</th>
    <th>813</th>
    <th>814</th>
    <th>815</th>
    <th>816</th>
    <th>817</th>
    <th>818</th>
    <th>819</th>
    <th>820</th>
    <th>821</th>
    <th>822</th>
    <th>823</th>
    <th>824</th>
    <th>825</th>
    <th>826</th>
    <th>827</th>
    <th>828</th>
    <th>829</th>

---

## Page 5

REACTOR POWER MEASUREMENT AND HEAT TRANSFER PERFORMANCE IN THE MOLTEN SALT REACTOR EXPERIMENT

C. H. Gabbard

ABSTRACT

The operating power of the MSRE was routinely determined by a heat balance on the fuel and coolant salt systems performed by the on-line computer. This gave a calculated full-power level of 8.0 MW. However, changes in the isotopic composition of uranium and plutonium in the fuel salt indicated a power lower than the 8 MW by about 7 - 10%. Attempts to resolve this discrepancy included a measurement of the coolant salt flow rate by the radioactive decay of activation products in the coolant salt, a recalculation of the coolant system pressure drop, and a heat balance on the air side of the coolant radiator. These efforts to date have been inconclusive, but the coolant salt flow rate was found to be the only potential source of significant error in the heat balance. A calibration check of the differential pressure cells reading the coolant flow venturi will be made during the scheduled post-operation examinations.

The heat-removal capabilities of the fuel salt to coolant salt heat exchanger and coolant salt to air radiator were below the predictions of the original design calculations and limited the full-power output of the MSRE. In the case of the primary heat exchanger, the overestimate was due to the use of erroneous, estimated physical property data, the thermal conductivities in particular, for the fuel and coolant salts. When accurate, measured values of physical properties were used with the heat transfer relationships for conventional fluids, the calculated performance of the primary heat exchanger agreed with the observed value. In the case of the radiator, the overestimate in the design was only partially explained by the improper selection of an air "film" temperature.

There was no decrease in heat transfer capability of the two heat exchangers over more than 3 years of operation.

Keywords: MSRE, heat balance, heat transfer, heat exchanger, fused salts, performance, operation, reactor.

---

## Page 6

INTRODUCTION

Operation of the Molten Salt Reactor Experiment (MSRE) from 1966 through 1969 provided a unique opportunity to measure heat transfer in equipment using molten fluoride salts in the temperature range of 1000 - 1200°F over an extended period of time. Analysis of these data has led to conclusions regarding the adequacy of conventional design procedures and the change (or lack thereof) in heat transfer resistances in this molten-salt system over more than 3 years of operation. This report describes the problems associated with measuring the power of the MSRE, then deals with predicted and observed heat transfer coefficients.

The MSRE design and operation are described in detail in References 1 and 2. Figure 1 shows the layout of the important components. Fuel salt was circulated at about 1200 gpm through the core, where it was heated by the fission chain reaction, then through a 279-ft^2, cross-baffled shell-and-tube heat exchanger where it transferred heat to a second salt flowing through 1/2-inch tubes. Heat was removed from the coolant salt and dissipated to the atmosphere in an air-cooled heat exchanger ("coolant radiator") with 3/4-inch tubes.

MEASUREMENT OF REACTOR POWER

The official operating power of the MSRE was determined by making a heat balance around the fuel and coolant systems. This heat balance, which was routinely calculated by the on-line computer, is more fully described in References 3 and 4. The various nuclear power instrumentation systems (linear chambers, fission chambers, and safety chambers) were calibrated to agree with the nuclear power as indicated by the heat balance.

The heat balances calculated through March 1968 indicated a nominal full-power level of about 7.2 MW. There was some reason to suspect this value, however, because data from reactor operation at different power levels strongly suggested that the coolant salt specific heat was a constant rather than the temperature-dependent relation that was being used

---

## Page 7

REMOTE MAINTENANCE CONTROL ROOM
REACTOR CONTROL ROOM
1. REACTOR VESSEL
2. HEAT EXCHANGER
3. FUEL PUMP
4. FREEZE FLANGE
5. THERMAL SHIELD
6. COOLANT PUMP
7. RADIATOR
8. COOLANT DRAIN TANK
9. FANS
10. DRAIN TANKS
11. FLUSH TANK
12. CONTAINMENT VESSEL
13. FREEZE VALVE

Fig. 1. Layout of the MSRE

---

## Page 8

in the heat balance.5 Two laboratories (ORNL and the National Bureau of Standards) independently measured the coolant salt specific heat, arriving at values in good agreement with each other but substantially higher (in the MSRE temperature range) than the previously used value.6 The new measurements also showed virtually no variation with temperature. The new, constant value of the specific heat was incorporated into the computer prior to the beginning of operation on U-233 fuel in January 1969. The calculated full-power level was changed from 7.2 to 8.0 MW as a result of the specific heat revision.

As results of precision isotopic analyses of the heavy elements in the fuel salt became available, independent determinations of reactor power were obtained from the changes in uranium and plutonium isotopic compositions. The most recent evaluations of these isotopic data yielded a full-power level of 7.34 ± 0.09 MW (References 7 and 8). The heat balance calculation has been reviewed as described below in attempts to resolve the discrepancy between the measured heat balance power and the power indicated by the changes in isotopic composition of the fuel salt.

Normal Heat Balance Calculation

At significant power levels, the dominant term in the heat balance was the heat removed from the coolant salt at the radiator. From Table I, which shows the relative importance of the various terms in the heat balance for operation at full power, it is clear that there was little opportunity for significant overall error due to the other terms.

The heat removed at the radiator was calculated from the mass flow rate, the specific heat of the coolant salt, and the temperature drop across the radiator. Possible sources of error in each of these were examined.

The salt temperature drop across the radiator was measured at thermocouple wells at the inlet and outlet. Three calibrated thermocouples were installed in each well with two from each well being used in the heat balance. Although the laboratory calibrations of the thermocouples indicated a ΔT error of about -0.3°F, there was concern that larger systematic

---

## Page 9

Table I

Typical Values in MSRE Heat Balance at Full Power

<table>
  <tr>
    <th></th>
    <th>MW</th>
  </tr>
  <tr>
    <td>Heat removed from coolant salt at radiator</td>
    <td>7.853</td>
  </tr>
  <tr>
    <td>Heat removed by cooling water</td>
    <td>0.341</td>
  </tr>
  <tr>
    <td>Heat removed by component cooling air</td>
    <td>0.016</td>
  </tr>
  <tr>
    <td>Heat removed by fuel pump oil</td>
    <td>0.003</td>
  </tr>
  <tr>
    <td>Unaccountable heat losses</td>
    <td>0.011</td>
  </tr>
  <tr>
    <td>Power input to electric heaters</td>
    <td>-0.175</td>
  </tr>
  <tr>
    <td>Power input to fuel pump</td>
    <td>-0.035</td>
  </tr>
  <tr>
    <td>Power input to space coolers</td>
    <td>-0.007</td>
  </tr>
  <tr>
    <td>Power input to coolant pump impeller</td>
    <td>-0.036</td>
  </tr>
  <tr>
    <td>Nuclear power generated</td>
    <td>7.971</td>
  </tr>
</table>

errors might exist in the installed condition. To test this possibility, in November, 1969 the reactor system was operated isothermally at 1210°F, 1070°F, and 1010°F to determine the error that would actually occur in operation over the temperature range of the coolant system. The indicated \( \Delta T \) error for the coolant system at full power was +0.23°F which would cause a 0.4% overestimate in the calculated power. A second test to determine the influence of the radiator air flow on the thermocouple readings showed no detectable effect.

The coolant salt density is believed to contribute a \( \pm 1\% \) uncertainty to the heat removal term, and the revised specific heat measurement had a stated uncertainty of \( \pm 1.4\% \).

The only remaining potential source of a significant error is in the measurement of the coolant salt volumetric flow rate. The volume flow rate of the coolant salt was measured at the radiator inlet by a venturi

---

## Page 10

flow meter with two channels of readout. Each readout channel consists of a differential pressure cell and the associated electronics to supply a linear flow signal to the computer. The differential pressure cells are connected to the venturi pressure taps and are isolated from the high-temperature salt by metal diaphragm seals and NaK-filled lines. A review of the venturi manufacturer's calibration data disclosed an error in converting the differential head from water to mercury which had caused a 2.9% reduction in the measured flow rate9 and in the radiator heat-removal term. Another possibility for error, which still exists, is in the calibration of the differential pressure cells. The flowmeter readings were checked for evidence of trapped gas or compressibility in the NaK-filled lines by observing the flow readings as the coolant system overpressure was increased from 5 to 65 psi during a coolant system pressure test. There were essentially no indicated flow changes on either channel during this test. The actual range calibration of the differential pressure cells cannot be checked until later this year when the coolant piping will be cut so that known pressure signals can be applied to the cells.

Two independent attempts to determine the coolant salt flow rate are described below. However, the results of these two efforts were inconclusive and the final assessment of the flow rate will be made from the calibration check of the differential pressure cells.

Taking the nominal full power of 8.0 MW and applying the 2.9% flow error and the 0.4% \( \Delta T \) error, the heat balance would indicate a power level of 8.2 \( \pm \) 0.16 MW as compared to 7.34 \( \pm \) .09 MW indicated by the isotopic analysis of the fuel. If all of this discrepancy were assigned to the coolant salt flow rate in the heat balance, the flow rate would have to be lowered from the nominal value of 850 gpm to 770 gpm.

Coolant Salt Flow Measurement by Decay of Circulating Activation Products

Because the accuracy of the differential pressure cells reading the coolant salt flow venturi could not be checked until some months after the end of reactor operation, an attempt was made during the last power run in December 1969 to measure the coolant salt flow rate by the decay of activation products in the salt. Nitrogen-16 and fluorine-20 were produced

---

## Page 11

in the coolant salt by neutron reactions with fluorine in the heat exchanger. These activities then decayed with half-lives of 7.4 sec and 11.2 sec respectively as the salt was pumped around the coolant loop. We were also hopeful of finding long-lived activities from impurities in the salt that would have been useful in making a geometry calibration of the equipment. A high resolution gamma spectrometer with a 4096-channel analyzer was available for detecting and counting the various energy peaks that might be present.

Two holes were drilled in the high-bay floor to the coolant cell so that the coolant salt piping could be scanned at two locations while the reactor was operating at full power. These two locations were separated by a total circulating salt volume of 20.9 ft^3 which included the radiator, the coolant pump, and the 205 line. This volume would give decay times of 1 and 1.5 half-lives respectively for the ^{20}F and ^{16}N at the design flow rate. Correction factors were estimated to account for the effects of mixing by the side stream through the relatively stagnant coolant pump tank and for the effects of the line-205 flow that bypassed the radiator volume. The effects of possible flow variations through different sections of the radiator tube bundle were found to be negligible.

Preliminary data showed that the background count was obscuring the count from the coolant piping. Lead bricks were stacked around the detector to reduce the background count and the diameter of the collimator used to aim the detector was increased from 1/8-in. to 1/2-in. to increase the count rate from the coolant line. The background remained high compared to the count rate from the coolant cell, but the ability to resolve the count rate into discrete energy peaks and the limited time available for the experiment led us to begin the actual data collection. Although the background count was higher than desired for the experiment, the radiation was below 2 mR/hr and was not a biological hazard.

Data were collected on magnetic tape for a total active counting time of about 11 hours at each of the locations on the coolant piping. Two sets of data were taken at the second location with about six inches of lead shielding between the detector and the hole to the coolant cell.

---

## Page 12

The first count measured the background count in the high bay, and the second count was taken with a small \(^{56}\)Co source to calibrate the gamma energy to the channel number of the analyzer.

The data were analyzed by a computer program which gave the integral count rate for each energy peak in the spectrum. The background count appropriate for each particular peak was automatically subtracted by the computer program. A comparison of the two gamma spectra with and without the lead shielding between the detector and coolant piping indicated that only the 1.63-Mev energy peak from \(^{20}\)F would be useful in calculating the coolant flow rate. None of the other peaks, including two that corresponded to the 6.13 and 7.12-Mev gammas from \(^{16}\)N, were attenuated by the six inches of lead shielding. These energy peaks that were not attenuated were believed to be capture gammas from the reactor cell shielding. The detector was located near the ends of the top shield blocks at the southwest corner of the high bay and there was a field of gamma photons and fast neutrons from beneath the top shield blocks.

The coolant salt flow rate as calculated from the decay of the 1.63-Mev photons from \(^{20}\)F was 610 gpm as compared to 850 gpm indicated by the flow venturi. Although the 610 gpm is probably 20 to 30% below the actual flow and the measurement was not useful for its intended purpose of resolving the power discrepancy, this method of measuring the flow rate appears to be feasible if the proper precautions are taken in setting up the experiment. The largest source of error in the experiment was probably in the geometry differences between the two scanning points. This type error could possibly be eliminated by a more careful design of the counting stations to ensure low background and similar counting geometries, or by spiking the coolant salt with a longer-lived activity that would be essentially uniform throughout the coolant loop. This activity could then be used to provide a geometry calibration factor between the two counting stations. Other important sources of error could be in the effective salt volume between the two stations or in the effects of the high background. The reactor was shut down a short time after the data were taken and there was no opportunity to refine the experiment.

---

## Page 13

Coolant System Pressure Drop

The coolant salt flow rate of 850 gpm measured by the flow venturi was within the range originally predicted from the calculated coolant system pressure drop and the performance characteristics of the coolant pump. A range of 850 to 940 gpm had been originally predicted by allowing a ± 10% variation on the calculated pressure drop and a ± 5% flow variation on the coolant pump. A flow rate 10% below the design range would require a large error in the head loss calculation or an unreasonably poor pump efficiency.

There is no convenient way to check the performance curve of the installed coolant pump, but the system head loss was recently recalculated by the writer at the design flow rate of 850 gpm. Table II gives the revised head losses of the various components of the coolant system. Allowing for a ± 15% uncertainty in salt viscosity, the calculated coolant system head loss ranged from 94 to 99 feet of salt as compared to the original design value of 78 ft. Actually, a somewhat greater uncertainty band is probably required to account for the selection of friction factors and coefficients for entry and exit losses. The head loss of 99 ft would give a predicted minimum flow of about 800 gpm based on the coolant pump water test data and allowing for a 5% lower flow in the MSRE than in the water test pump. However, this cannot be taken as a precise flow calculation because there are a large number of assumptions in the pressure drop calculation and because the actual coolant pump characteristic curve might not be within the 5% margin. The minimum predicted flow rate of 800 gpm is still above the 770 gpm required to resolve the discrepancy in reactor power.

---

## Page 14

Table II

Calculated Head Loss of
MSRE Coolant Systems Components
At 850 gpm

<table>
  <tr>
    <th>Item</th>
    <th>Head Loss (ft of salt)</th>
  </tr>
  <tr>
    <td>Line 200</td>
    <td>13.8</td>
  </tr>
  <tr>
    <td>Line 201</td>
    <td>13.8</td>
  </tr>
  <tr>
    <td>Line 202</td>
    <td>11.8</td>
  </tr>
  <tr>
    <td>Heat Exchanger</td>
    <td>28.0</td>
  </tr>
  <tr>
    <td>Radiator</td>
    <td>29.0</td>
  </tr>
  <tr>
    <td>Total</td>
    <td>96.4</td>
  </tr>
</table>

Air Heat Balance Calculation

The radiator air system provided an opportunity to make an independent measurement of the operating power of the reactor. Heat balances on the air system were completed in May 1966 and these were in general agreement with the salt heat balances using the revised value of the coolant salt specific heat. The stack air outlet temperature for these heat balances was measured at a single point near the stack wall and the air flow measurement was based on the reading of a pitot-venturi flowmeter at the center of the stack. The relation between the flowmeter reading and the total stack flow had been previously determined at several flow rates from velocity profiles taken with a hot wire anemometer. These velocity profiles were taken at ambient air temperature. This measurement related the total stack air flow directly to the computer readout of the flowmeter output and did not involve the manufacturer's output vs velocity calibration data.

---

## Page 15

The only point at which air velocities could be measured was at a location about 50 feet up the 75-ft high, 10-ft-diameter air stack. This location would give upstream and downstream L/D ratios of 5 and 2.5 respectively. Both upstream and downstream distances are insufficient to ensure a normal flow distribution, and flow disturbances could be introduced by either the sharp 90° corner at the bottom of the stack or by wind effects at the top of the stack.

Since the air stack could also have a temperature distribution as well as a velocity distribution and since the velocity distribution might change under actual operating conditions, two air heat balances were completed in the fall of 1969. For these heat balances, the mounting of the pitot-venturi was modified and a thermocouple was added so that velocity and temperature traverses could be taken on two perpendicular diameters across the stack while the reactor was operating at power. A new velocity calibration was also completed on the pitot-venturi prior to using it in running the traverses.

The new pitot-venturi calibration gave air flow rates below those obtained previously. Figure 2 shows a comparison of the new calibration and flow equation with the previously used stack flow relationship and with the manufacturer's calibration data. The new calibration, which was in general agreement with the manufacturer's data, was adopted.

Air heat balance data were taken at two operating conditions of the reactor, one at the nominal full-power condition and the other at highest power attainable with one blower. The results of the two air heat balances are shown in Table III. Previous heat balances had given higher results more in agreement with the salt heat balances. The main difference in the air heat balances was in the lower air flow rates indicated by the new calibration of the pitot-venturi. Figure 3 shows the velocity and temperature distributions across the radiator stack for the full-power condition. The average velocity for the two traverses shown was 3270 fpm as compared to 3475 fpm which would have been obtained with the previously used flow measurement. The temperature distribution is shown as a temperature rise above ambient air temperature because the ambient temperature changed during the time data were being taken. Similar distributions were

---

## Page 16

ORNL-DWG 70-5358

14.3 psia, 77 °F

V = 1254.78 \Delta P^{0.53092} + 181

○ LABORATORY CALIBRATION
● MSRE STACK CALIBRATION
▲ MANUFACTURERS CALIBRATION

AIR VELOCITY (ft/min)

\Delta P (in. H_2O)

Fig. 2. Calibration of Pitot-Venturi Air Flow Meter

---

## Page 17

Table III

Results of MSRE Air Heat Balances

<table>
  <tr>
    <th></th>
    <th>I</th>
    <th>II</th>
  </tr>
  <tr>
    <td>Heat Removed by Radiator Air Flow (MW)</td>
    <td>7.335</td>
    <td>4.93</td>
  </tr>
  <tr>
    <td>Heat Removed by Cooling Water (MW)</td>
    <td>0.343</td>
    <td>0.295</td>
  </tr>
  <tr>
    <td>Heat Removed at Component Cooling Pump (MW)</td>
    <td>0.0166</td>
    <td>0.017</td>
  </tr>
  <tr>
    <td>Electric Power Input</td>
    <td>-0.679*</td>
    <td>-0.421*</td>
  </tr>
  <tr>
    <td>Nuclear Power by Air Heat Balance (MW)</td>
    <td>7.01</td>
    <td>4.82</td>
  </tr>
  <tr>
    <td>Computer Heat Balance Power (MW)</td>
    <td>7.96</td>
    <td>6.31</td>
  </tr>
  <tr>
    <td>Ratio of Air Heat Balance Power/Salt Heat Balance Power</td>
    <td>0.881</td>
    <td>0.764</td>
  </tr>
</table>

*These values include the power input to the radiator heaters and to the main and annulus blowers in addition to the electric power input applicable to a salt heat balance.

---

## Page 18

ORNL—DWG 70—5357

AIR TEMPERATURE RISE (°F)
NORTH—SOUTH
EAST—WEST

AIR VELOCITY (fpm)
AVERAGE VELOCITY PER MSRE STACK CALIBRATION
AVERAGE VELOCITY

STACK POSITION (ft)
N AND E   S AND W

Fig. 3. Air Velocity and Temperature Distribution in MSRE Radiator Stack at Nominal Full Power

---

## Page 19

obtained for the partial power operation. The large variations in these velocity distributions are an indication of the difficulty in obtaining an accurate flow measurement.

At the present time, the accuracy of the salt heat balance must be given precedence over the air heat balance for the following reasons.

1. The two air heat balances taken at different power levels were inconsistent with each other as indicated by the ratios of air heat balance power to salt heat balance power shown in Table III. The salt heat balance power at various power levels was in agreement with the neutron flux power indication from the compensated ion-chamber and was therefore proportional to the actual power.
2. The difficulty in obtaining the true air flow and temperature rise with the large variations as shown in Figure 3.
3. Unaccounted heat losses and air leakages from the radiator enclosure.

The construction and instrumentation of the radiator air system were not intended for precision measurements as required for a heat balance and therefore the difficulties encountered were not surprising.

PERFORMANCE OF THE MAIN HEAT EXCHANGER AND RADIATOR

The initial escalation of the MSRE power level in April and May of 1966 showed that the heat transfer capability was below the design prediction for both the primary heat exchanger and the radiator. With the reactor system operating within its design temperature range, the maximum power level of the reactor as calculated by the computer heat balance was limited by these components to about 7.2 MW as compared to the nominal full-power rating of 10 MW. Slightly higher power could have been achieved by raising the fuel temperature, but the large temperature increase required to obtain only a small power increase made this impractical.

The original designs of both the heat exchanger and the radiator were reviewed to determine the cause of the lower than expected performance. The actual operating performance was also carefully monitored

---

## Page 20

to determine if the reduced performance was caused by some factor associated with the operation. A more complete discussion of the initial evaluation of this problem is given in Reference 10.

Design Review

Primary Heat Exchanger

The primary heat exchanger is a conventional cross-baffled, U-Tube exchanger as shown in Fig. 4. Fuel salt circulates on the shell side at 1200 gpm and coolant salt circulates at about 850 gpm through the tubes. The exchanger now contains 159 half-inch tubes on a triangular pitch. For a more detailed description, see Reference 1.

The methods used in the design of the MSRE heat exchanger are those commonly followed in designing heat exchangers of this type. The tube-side coefficient was computed from the Sieder-Tate equation, and the shell-side coefficient was computed from a correlation by Kern.11 Implicit in the use of these procedures is the assumption that the fused salts behave as normal fluids. Previous heat transfer work on fused salts had shown this to be a valid assumption for both flow inside tubes and on the outside of tube bundles.12,13

The design calculations tend to give a conservatively low prediction of the heat-transfer capability (effective UA) for four reasons. First, the correlation for shell-side coefficient by Kern is conservative, i.e., his design curve falls below the data points rather than through the mean. This would tend to make the predicted shell-side coefficient low by 0 - 20%. Since the shell-side resistance is about a third of the total, the effect of this conservatism on the predicted overall coefficient, U, is about 0 - 6%. Second, the predicted coefficient would also be low because an additional resistance of about 11% was added arbitrarily to allow for scale. This was done even though it has been shown, both in and out of pile, that the salts do not corrode or deposit scale on Hastelloy-N under MSRE operating conditions. The third conservative approximation was in the definition of the effective heat-transfer surface area. Here no credit was taken for the bent part of the tubes, i.e., the active length

---

## Page 21

ORNL-LR-DWG 52036R2
FUEL INLET
1/2-in.-OD TUBES
CROSS BAFFLES
THERMAL-BARRIER PLATE
TUBE SHEET
COOLANT INLET
COOLANT-STREAM SEPARATING BAFFLE
COOLANT OUTLET
FUEL OUTLET
16.4-in. OD x 0.2-in. WALL x 8-ft LONG
Fig. 4. MSRE Primary Heat Exchanger

---

## Page 22

of the tube was taken to be the straight portion between the thermal barrier near the tube sheet and the last baffle. This approximation was made in recognition that the thermal efficiency of the return bends might be less than that of the straight portions. Nevertheless, this region contains 7 to 8 percent of the total tube area and will transfer a significant amount of heat. Finally an additional 8% of active heat-transfer area was added to the computed requirement as a contingency factor. The net result is that a deliberate margin for error of over 20% was included in the heat exchanger design.

Between the design and the operation of the heat exchanger, some modifications were made. When the heat exchanger was hydraulically tested with water before being installed in the reactor, the shell-side pressure drop was excessive and the tubes vibrated. To reduce the high pressure drop, the outermost row of four tubes was removed and the corresponding holes in the baffle plates were plugged. To alleviate the tube vibration problem, an impingement baffle was placed at the fuel salt inlet. In addition the tubes were "laced" with rods next to each baffle plate to restrain the lateral movement of the tubes. A laced structure was also built up in the return bend to make these tube projections behave as a unit, and the tubes essentially support each other. No attempt was made to measure the overall heat-transfer coefficient, but it does not appear that these changes were enough to affect the conservatism in the original design. The effect of the rods and impingement baffle was probably negligible. The loss in heat transfer by the removal of the four tubes was also relatively small. The heat-transfer area of the removed tubes was only about 2.5% of the total; the effect on capacity was probably less because these particular tubes, by virtue of their proximity to the shell, would be expected to have heat-transfer coefficients below the average.

At the time the design review was completed in the summer of 1966, we concluded that the design methods were appropriate, the assumptions conservative, and that subsequent modifications should not have used up the margin of safety believed to be provided in the design.

---

## Page 23

The three remaining possible causes of the low heat transfer were:
1. That a buildup of scale was occurring on the tubes even though this was believed impossible.
2. That the tube surfaces were being blanketed with a gas film.
3. The physical properties of the fuel and coolant salts used in the design were not the correct values.
Subsequent operation of the reactor, as discussed later in the report, showed that the heat transfer was constant with time, indicating no buildup of scale and that there was no evidence of gas filming. However, a re-evaluation of the physical properties showed that the thermal conductivity of both the fuel and coolant salt was sufficiently below the value used in the design to account for the overestimate of the overall coefficient. Table IV on page 23 of this report shows a comparison of the original physical property data to the latest values and shows the effect on the calculated heat transfer coefficients.

Coolant Radiator

The heat-transfer surfaces of the radiator consist of 120 unfinned 3/4-inch tubes, each about 30 ft long. The S-shaped tube bundle, consisting of 10 staggered banks of 12 tubes each, is located in a horizontal air duct so that air blows across the tubes at right angles. Doors can be lowered just upstream and downstream of the tubes to vary the air flow over them. A bypass duct with a controlled damper and the option of using either one or two blowers provide other means of varying the air pressure drop across the radiator. A detailed description of the radiator and its enclosure is given in Reference 1.

As in the design of the primary heat exchanger, the Sieder-Tate equation was used to calculate the heat-transfer coefficient on the inside of the tubes. The same comments as to validity of method and accuracy of salt properties apply in both designs. In the radiator, however, only 2% of the calculated heat-transfer resistance was inside the tubes, so no conclusions with regard to accuracy of the inside film calculations can be drawn from the observed performance.

---

## Page 24

Over 95% of the resistance is on the air side. This coefficient was calculated using an equation by Colburn recommended by McAdams.14 This equation is well-proven for cross-flow geometries identical in all essentials to the MSRE radiator. The difficulty with applying the equation to the MSRE design is the very large difference between the tube temperature and the bulk temperature of the air. The physical properties of the air vary so much over this range that relatively large variations in the heat-transfer coefficient can be calculated depending on which temperature is selected for the evaluation of the physical properties. The MSRE design calculation used air properties at the temperature of the outside surface of the tubes. The procedure recommended by McAdams is to evaluate the properties at a "film temperature" defined as the average of the surface and the bulk air temperatures. Had this been done, the outside film coefficient (and the overall coefficient) calculated for the MSRE radiator would have been lowered from 60 to 51.5 Btu/(hr-ft^2-°F). Even lower values would have resulted if the physical properties had been evaluated nearer the temperature of the bulk of the air.

The heat-transfer coefficient calculated using the recommended air film temperature was still greater than the observed value by about 20%. A contingency factor of this magnitude would not be unreasonable when the large air-to-tube surface temperature difference is considered and when the unconventional geometry of the tube bundle within its enclosure is considered. However, the original radiator design had included only a 4% overdesign.

Analysis of Performance

Primary Heat Exchanger

The heat transfer performance of the main heat exchanger has been monitored throughout the power operation of the MSRE by two methods. The overall heat transfer coefficient was evaluated by a procedure described in References 10 and 15 which was developed to eliminate the effects of certain types of thermocouple errors. The overall coefficient was calculated from the equations:

---

## Page 25

\[
\frac{d(\alpha + \beta)}{d(\alpha - \beta)} = e^{\lambda}
\]
\[
\lambda = \frac{UA}{F_c C_c} \sqrt{1 + \left( \frac{F_c C_c}{F_f C_f} \right)^2 },
\]
where
\[
\begin{array}{ll}
\alpha \text{ and } \beta & \text{Temperature parameters evaluated by on-line computer,} \\
U & \text{Overall heat transfer coefficient,} \\
A & \text{Heat exchanger surface area,} \\
F_f, F_c & \text{Mass flow rates of fuel and coolant, and} \\
C_f, C_c & \text{Specific heats of fuel and coolant.}
\end{array}
\]
The value of the derivative \( d(\alpha + \beta)/d(\alpha - \beta) \) was determined from the slope of the line obtained by plotting \( (\alpha + \beta) \) vs \( (\alpha - \beta) \) at several different power levels. Thus a short period at steady-state operation at several power levels was required for each measurement at the heat transfer coefficient.

A more convenient method of monitoring the heat exchanger for changes in performance was the heat transfer index (HTI). The HTI was evaluated at full power and was defined as the ratio of the heat balance power to the temperature difference between the fuel and coolant salts entering the heat exchanger. Figure 5 shows the HTI and overall "U" of the heat exchanger taken over the life of the reactor. These plots indicate that there has been no deterioration of performance over the life of the reactor and that there has been no detectable tube fouling or scale buildup in a period of about 3-1/2 years of reactor operation. This would imply that the total operating life of the reactor, including about 26,000 hours of salt circulation, has been without scale buildup.

The circulating gas volume in the fuel salt has varied from 0 to 0.6% during different periods of reactor operation. A test was conducted during the early power operation to determine if gas filming of the tube surfaces could be causing the lower than predicted heat transfer. The test was conducted by rapidly venting gas overpressure from the fuel

---

## Page 26

HEAT TRANSFER COEFFICIENT
HEAT TRANSFER INDEX
HEAT TRANSFER COEFFICIENT (Btu hr⁻¹ ft⁻² °F⁻¹)
HEAT TRANSFER INDEX (MW/°F)
J F M A M J J A S O N D 1967
J F M A M J J A S O N D 1968
J F M A M J J A S O N D 1969
Fig. 5. Observed Performance of MSRE Heat Exchanger

---

## Page 27

system and observing the fuel and coolant temperatures for changes that would be indicative of an expanding gas film. There were no detectable changes in the temperatures. The heat transfer index also did not show any changes that could be related to the longer term changes in the gas void.

When the MSRE was first operated at significant power levels, the heat exchanger performance was observed to be below the design value. Reference 10 presents a complete discussion of this problem and the possible causes. The conclusions reached were that the heat exchanger had been properly designed using the salt physical property data available at that time but that some of the physical properties, the thermal conductivities in particular, were substantially below the values used in the design. Table IV shows a comparison of the physical property data used in the original design to the current date. The heat transfer coefficients calculated by the conventional design procedures using these two sets of data are also shown.

Table IV

Physical Properties of Fuel and Coolant Salts Used in MSRE Heat Exchanger Design and Evaluation

<table>
  <tr>
    <th rowspan="2"> </th>
    <th colspan="2">Original</th>
    <th colspan="2">Current</th>
  </tr>
  <tr>
    <th>Fuel</th>
    <th>Coolant</th>
    <th>Fuel</th>
    <th>Coolant</th>
  </tr>
  <tr>
    <td>Thermal Conductivity, Btu/(hr-ft-°F)</td>
    <td>2.75</td>
    <td>3.5</td>
    <td>0.832</td>
    <td>0.659</td>
  </tr>
  <tr>
    <td>Viscosity, lb/(ft-hr)</td>
    <td>17.9</td>
    <td>20.0</td>
    <td>18.7</td>
    <td>23.6</td>
  </tr>
  <tr>
    <td>Density, lb/ft³</td>
    <td>154.3</td>
    <td>120.0</td>
    <td>141.2</td>
    <td>123.1</td>
  </tr>
  <tr>
    <td>Specific Heat, Btu/(lb-°F)</td>
    <td>0.46</td>
    <td>0.57</td>
    <td>0.4735</td>
    <td>0.577</td>
  </tr>
  <tr>
    <td>Film Coefficient, Btu/(hr-ft²-°F)</td>
    <td>3523</td>
    <td>5643</td>
    <td>1497</td>
    <td>1989</td>
  </tr>
  <tr>
    <td>Overall Coefficient, Btu/(hr-ft²-°F)</td>
    <td>1186</td>
    <td></td>
    <td></td>
    <td>618</td>
  </tr>
</table>

---

## Page 28

The measured overall heat transfer coefficients have ranged from 646 to 675 with an average of 656 Btu/(hr-ft^2-°F) for 8 measurements. These measurements were made on the basis of nominal full power at 8.0 MW and a coolant salt flow of 850 gpm. If the actual flow rate were 770 gpm, which would be the flow consistent with a power level of 7.34 MW, the measured overall coefficient would be 594 as compared to a calculated value of 599 Btu/(hr-ft^2-°F). These measured coefficients were based on a total effective surface area of 279 ft^2. This area includes the U-bends but excludes the area between the tubesheet and its thermal barrier. The original design calculations excluded the area in the bends to provide an additional margin of safety. The above data show that the conventional heat transfer correlations are applicable to molten-salt heat exchangers and that the erroneous physical property data used in the original design was the only cause for the overestimate of the heat transfer capability.

In all other respects, the heat exchanger performance has been faultless. There has been no indication of leakage either to the outside or between the fuel and coolant salts, no indication of tube vibrations after the modifications mentioned earlier, and no indications of flow restrictions.

Coolant Radiator

Although the radiator was monitored continuously during power operation of the reactor for changes in performance, the only measurements of the heat transfer coefficients were made in 1966. The design and instrumentation of the radiator and its enclosure were not intended to provide data for an accurate determination of the radiator heat transfer coefficient. However, these coefficients could be estimated from the available data at any time the radiator doors were fully open. The overall coefficients were calculated using the standard heat transfer equation.

\[
Q = UA \Delta T_m
\]

where

Q = transferred heat from coolant salt heat balance,
U = overall heat transfer coefficient,
A = heat transfer areas 706 ft^2, and
\(\Delta T_m\) = mean temperature difference.

---

## Page 29

The difficulty in applying this equation was in the measurement of the outlet air temperature. A direct measurement at the top of the air stack could be made only when the bypass damper was completely closed and then a correction was required to account for the air flow from the annulus blowers. For other conditions, the outlet air temperature was calculated from a salt and air heat balance across the radiator. The air flow and temperature measurements were made with the original instrumentation and stack flow calibration discussed in the Air Heat Balance section of this report. No attempt has been made to reevaluate the radiator heat transfer based on the recent flow or temperature traverses because of the discrepancies that still exist in these measurements.

The radiator overall heat transfer coefficients vs air pressure drop assuming a nominal full power of 8.0 MW are shown in Fig. 6. The discontinuity when the second blower was energized was originally believed to be the result of direct air impingement from the second blower. However, this could be a result of flow or temperature errors and the calculational procedures. The observed overall coefficient evaluated at full power was 42.7 Btu/(hr-ft^2-°F) as compared to the corrected design value 51.5 Btu/(hr-ft^2-°F).

In all other respects, the performance of the radiator was completely satisfactory. The heat transfer remained constant through the life of the reactor and there were no salt leaks or other difficulties with the radiator itself. There were some early difficulties with the radiator enclosure which are discussed in another report.16 These difficulties were eliminated by modifications to the enclosure and doors.

---

## Page 30

ORNL-DWG 67-2155A

OVERALL HEAT TRANSFER COEFFICIENT (Btu/hr. ft^2 °F)

TWO BLOWERS
ONE BLOWER

AIR PRESSURE DROP (in. H_2O)

Fig. 6. Observed Performance of MSRE Radiator

---

## Page 31

CONCLUSIONS AND RECOMMENDATIONS

The MSRE heat exchanger and radiator performed completely satisfactorily except that the heat removal capability was less than intended. In regard to the overall operation of the MSRE, the power limitation imposed by the heat removal system was not a serious problem. All of the goals of the MSRE were successfully achieved at the attainable power level.

The analysis of the primary heat exchanger performance showed that the conventional heat transfer correlations are applicable to molten salts: the initial overestimate of the heat exchanger performance was completely resolved by the revised physical property data for the fuel and coolant salts. Operation for more than 3 years showed no loss in heat transfer capacity with time as a result of corrosion, scale, flow bypassing, or flow restrictions.

In the case of the radiator, a discrepancy still exists between the calculated and observed performance. The cause for this discrepancy has not been definitely established. It would appear that: (1) the air-side heat transfer correlation was not completely suitable for the large surface-to-air temperature difference that existed in the radiator, or (2) there were air flow leakages, bypassing, or air flow variations in this particular installation that caused the low heat transfer. Regardless of the reason for the overestimation of the radiator performance, it is clear that the 4% contingency factor in the original design was insufficient. The unusually low contingency factor for heat transfer equipment occurred because the basic radiator design was completed early in the MSRE design when the nominal design power was still 5 MW. The radiator and main heat exchanger were designed for 10 MW to ensure adequate performance. When the nominal power rating of the MSRE was later raised to 10 MW, the radiator had only a 4% overdesign. An obvious, but often ignored design principle, would be to evaluate the performance over the maximum possible range of the physical property data and operational variables and then use the resulting performance range as part of the basis in selecting a contingency factor. A larger degree of overdesign would have been indicated for the radiator if this procedure had been followed.

---

## Page 32

Thus far we have been unable to explain the discrepancy between the power indicated by the salt heat balance and that indicated by long-term changes in the isotopic composition of the fuel salt. The air heat balances indicated a lower power than the salt heat balance but the accuracy of these measurements is not sufficient to override the salt heat balance. The coolant salt flowmeter is the only element that has not yet been checked as thoroughly as possible. A lower coolant salt flow rate was indicated by the decay of circulating activation products and also by the recalculation of the coolant system head loss. However, neither of these methods is very accurate. The most reliable value of the flow rate should be determined from the planned calibration of the flow element differential-pressure cells.

---

## Page 33

REFERENCES

1. R. C. Robertson, MSRE Design and Operations Report, Part I, Description of Reactor Design, ORNL-TM-728, (January 1965).

2. P. N. Haubenreich and J. R. Engel, "Experience with the Molten-Salt Reactor Experiment," Nucl. Appl. and Tech., 8, 118 (1970).

3. R. H. Guymon, MSRE Design and Operations Report, Part VIII, Operating Procedures, ORNL-TM-908, Vol. II (January 1966).

4. G. H. Burger, J. R. Engel, and C. D. Martin, Computer Manual for MSRE Operators, internal memorandum MSR-67-19 (March 1967).

5. C. H. Gabbard, Specific Heats of MSRE Fuel and Coolant Salts, internal memorandum, MSR-67-19 (March 1967).

6. MSR Program Semiann. Progr. Rept., August 31, 1968, ORNL-4344, p. 103.

7. MSR Program Semiann. Progr. Rept., Feb. 28, 1970, ORNL-4548, Sect. 6.2.1.

8. MSR Program Semiann. Progr. Rept., Feb. 28, 1970, ORNL-4548, Sects. 10.3 and 10.4.

9. MSR Program Semiann. Progr. Rept., Aug. 31, 1969, ORNL-4449, p. 12.

10. C. H. Gabbard, R. J. Kedl, and H. B. Piper, Heat Transfer Performance of the MSRE Main Heat Exchanger and Radiator, internal memorandum ORNL-CF-67-3-38 (March 1967).

11. D. W. Kern, Process Heat Transfer, McGraw-Hill Co., Inc., New York, 1st Ed., p. 136, (1950).

12. H. W. Hoffman and S. E. Cohen, Fused Salt Heat Transfer — Part III, Forced Convection Heat Transfer in Circular Tubes Containing the Salt Mixture NaNO2-NaNO3-KNO3, ORNL-2433, (March 1960).

13. R. E. MacPherson and M. M. Yarosh, Development Testing and Performance Evaluation of Liquid Metal and Molten Salt Heat Exchangers, internal memorandum ORNL-CF-60-3-164 (March 1960).

14. W. H. McAdams, Heat Transmission, McGraw-Hill Co., Inc., New York, 3rd Ed., p. 272, (1954).

15. H. B. Piper, "Heat Transfer in the MSRE Heat Exchanger," Trans. Am. Nucl. Soc., Vol. 10 (supplement covering Conf. on Reactor Operating Experience), p. 29, July, 1967.

16. R. H. Guymon, MSRE Systems and Components Performance, ORNL-TM, to be published.

---

## Page 34

C.

---

## Page 35

INTERNAL DISTRIBUTION

1. J. L. Anderson
2. C. F. Baes
3. H. F. Bauman
4. S. E. Beall
5. M. Bender
6. C. E. Bettis
7. E. S. Bettis
8. D. S. Billington
9. F. F. Blankenship
10. E. G. Bohlmann
11. C. J. Borkowski
12. G. E. Boyd
13. R. B. Briggs
14. W. L. Carter
15. C. J. Claffey
16. C. W. Collins
17. J. W. Cooke
18. W. B. Cottrell
19-20. D. F. Cope, AEC-ORO
21. B. Cox
22. J. L. Crowley
23. F. L. Culler
24. S. J. Ditto
25. W. P. Eatherly
26. D. Elias, AEC-Washington
27. J. R. Engel
28. D. E. Ferguson
29. L. M. Ferris
30. A. P. Fraas
31. J. K. Franzreb
32. J. H. Frye
33. W. K. Furlong
34-38. C. H. Gabbard
39. R. B. Gallaher
40. W. R. Grimes
41. A. G. Grindell
42. R. H. Guymon
43. P. H. Harley
44. P. N. Haubenreich
45. H. W. Hoffman
46. A. Houtzeel
47. T. L. Hudson
48. P. R. Kasten
49. R. J. Kedl
50. M. T. Kelley
51. A. I. Krakoviak
52. T. S. Kress
53. J. A. Lane
54. Kermit Laughon, AEC-OSR
55. M. I. Lundin
56. R. N. Lyon
57. R. E. MacPherson
58. H. E. McCoy
59. H. C. McCurdy
60. C. K. McGlothlan
61-62. T. W. McIntosh, AEC-Washington
63. L. E. McNeese
64. J. R. McWherter
65. A. J. Miller
66. R. L. Moore
67. M. L. Myers
68. H. H. Nichol
69. E. L. Nicholson
70. A. M. Perry
71. B. E. Prince
72. G. L. Ragan
73. M. Richardson
74. D. R. Riley, AEC-Washington
75. R. C. Robertson
76-78. M. W. Rosenthal
79. H. M. Roth, AEC-ORO
80. J. P. Sanders
81. A. W. Savolainen
82. T. G. Schleiter, AEC-Washington
83. J. J. Schreiber, AEC-Washington
84. Dunlap Scott
85. R. M. Scroggins, AEC-Washington
86. M. Shaw, AEC-Washington
87. M. J. Skinner
88. A. N. Smith
89. I. Spiewak
90. D. A. Sundberg

---

## Page 36

INTERNAL DISTRIBUTION
(continued)

91. R. E. Thoma
92. D. B. Trauger
93. A. M. Weinberg
94. J. R. Weir
95. M. E. Whatley
96. J. C. White
97. G. D. Whitman
98. L. V. Wilson
99. Gale Young
100-101. Central Research Library (CRL)
102-103. Y-12 Document Reference Section (DRS)
104-106. Laboratory Records Department (LRD)
107. Laboratory Records Department — Record Copy (IRD-RC)
108. ORNL Patent Office

EXTERNAL DISTRIBUTION

109-123. Division of Technical Information Extension (DTIE)
124. Laboratory and University Division, ORO