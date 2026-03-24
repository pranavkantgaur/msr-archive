# ORNL-TM-2952



---

## Page 1

ORNL-TM-2952

Contract No. W-7403-eng-26

REACTOR DIVISION

PARAMETRIC SURVEY OF THE EFFECTS OF MAJOR PARAMETERS ON THE DESIGN OF FUEL-TO-INERT-SALT HEAT EXCHANGERS FOR THE MSBR

A. P. Fraas and M. E. LaVerne

NOVEMBER 1971

NOTICE
This report was prepared as an account of work sponsored by the United States Government. Neither the United States nor the United States Atomic Energy Commission, nor any of their employees, nor any of their contractors, subcontractors, or their employees, makes any warranty, express or implied, or assumes any legal liability or responsibility for the accuracy, completeness or usefulness of any information, apparatus, product or process disclosed, or represents that its use would not infringe privately owned rights.

OAK RIDGE NATIONAL LABORATORY
Oak Ridge, Tennessee 37830
operated by
UNION CARBIDE CORPORATION
for the
U.S. ATOMIC ENERGY COMMISSION

---

## Page 2

(There is no visible text on this page. Only a black crescent moon shape is present in the upper right corner.)

---

## Page 3

CONTENTS

ABSTRACT ................................................................. 1
INTRODUCTION ............................................................ 1
SUMMARY ................................................................. 2
ANALYSIS ............................................................... 4
    Design Bases and Criteria ............................................. 4
    Derivation of Heat Exchanger Equations ............................. 7
        Heat Balances .................................................. 7
        Convective Heat Transfer ....................................... 9
        Temperature Difference Between Fluids .......................... 9
        Pressure Drops ................................................ 10
        Shell Side Equivalent Diameter ................................. 11
    Solution of the Equations .......................................... 11
        Reduction to a Single Equation ................................. 11
        Computer Solution ............................................. 13
    Extensions of the Analysis ......................................... 13
        Other Fluids .................................................. 14
        Tube Patterns ................................................ 14
        Other Conditions .............................................. 14
PARAMETRIC STUDY ..................................................... 15
CHOICE OF INERT SALT ................................................ 29
    Materials Compatibility Considerations ............................ 29
    Melting Point ................................................... 30
    Leakage Problems ................................................ 32
    Off-Gas Problems ................................................ 33
    Heat Transfer Performance ......................................... 33
REFERENCES ........................................................... 35
APPENDIX A.  Solution of the Heat Exchanger Equations ............... 39
APPENDIX B.  FORTRAN Program for Computer Solution of the Heat Exchanger Equations ............................................. 43
APPENDIX C.  Sample Program Input and Output ........................ 49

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

PARAMETRIC SURVEY OF THE EFFECTS OF MAJOR PARAMETERS ON THE DESIGN OF FUEL-TO-INERT-SALT HEAT EXCHANGERS FOR MOLTEN SALT REACTORS

A. P. Fraas and M. E. LeVerne

ABSTRACT

The design of heat exchangers for molten salt reactors involves so many parameters and their interrelationships are so complex that it is difficult to envision the effects of the various trade-offs that can be made in attempts to optimize the system. This report presents a procedure for carrying out such analyses together with the results of a parametric study showing the effects of tube diameter, fuel pressure drop, inert salt pressure drop, and the temperature difference between the fuel and the inert salt with either NaBF4 or Flinak as the fluid in the intermediate heat transport system. An unusual design for a 2200 Mw(t), 100 Mw(e) power plant1 was used as the reference design for the detailed calculations of the parametric study presented in this report.

INTRODUCTION

In response to a request from R. B. Briggs of this Laboratory, A. P. Fraas worked out a conceptual design for a molten-salt breeder reactor in which the heat exchangers and the pumps were enclosed with the reactor in a single pressure vessel.1 This design approach was taken in part to minimize the fuel inventory in the system and in part to avoid difficulties with thermal stresses and possible thermal stress cracking that might be caused by differential expansion in connecting piping. Extremely difficult problems arise in piping systems in which the pipe length-diameter ratio is too low to give good flexibility for accommodation of the differential thermal expansion between the hot and cold portions of the system. This is particularly so because the system must also be designed to withstand a severe earthquake.

When the report describing the integrated reactor-heat exchanger design was circulated in rough draft form, quite a number of people raised questions with regard to the effects on fuel inventory of changes in the major design parameters. The analysis presented in the following section was therefore carried out to answer these questions. Inasmuch as the

---

## Page 6

calculational technique and computer program have general application, it seemed desirable to present the study in this report.

SUMMARY

An analysis has been made of the performance of fuel-to-inert-salt heat exchangers for the MSBR. Employing this analysis, a parametric study has been made of the effects on the heat exchanger design of changes in the input parameters of major interest. The result is to clarify the effects of the various trade-offs that can be made in attempts to optimize the system design. Table 1 is a concise summary of the principal results of the parametric study.

Table 1. Summary of Effects of Changes in Major Parameters on Number of Tubes, Tube Length, and Heat Exchanger Fuel Inventory

<table>
  <tr>
    <th rowspan="2">Parameter and Change</th>
    <th colspan="3">Approximate Percentage Effect</th>
  </tr>
  <tr>
    <th>Number of Tubes</th>
    <th>Tube Length</th>
    <th>Fuel Inventory</th>
  </tr>
  <tr>
    <td>Tube OD<br>3/8 to 5/16 in.</td>
    <td>+40</td>
    <td>-20</td>
    <td>-25</td>
  </tr>
  <tr>
    <td>Fuel \( \Delta p (\Delta p_{f}) \)<br>100 to 200 psi</td>
    <td>-5</td>
    <td>-10</td>
    <td>-30</td>
  </tr>
  <tr>
    <td>Salt \( \Delta p (\Delta p_{s}) \)<br>100 to 200 psi</td>
    <td>-25</td>
    <td>+25</td>
    <td>+20</td>
  </tr>
  <tr>
    <td>Salt<br>NaHF<sub>4</sub> to Flinak</td>
    <td>-10</td>
    <td>-10</td>
    <td>-20</td>
  </tr>
  <tr>
    <td>Temperature difference (\( \Delta T \))<br>100 to 125°F</td>
    <td>-10</td>
    <td>-15</td>
    <td>-25</td>
  </tr>
  <tr>
    <td>Temperature difference (\( \Delta T \))<br>100 to 150°F</td>
    <td>-15</td>
    <td>-30</td>
    <td>-40</td>
  </tr>
</table>

Minimization of the heat exchanger fuel inventory is highly desirable. As can be seen from Table 1, the fuel inventory can be reduced by decreasing the tube size, increasing the fuel pressure drop, changing the inert salt from NaHF<sub>4</sub> to Flinak, and by increasing the temperature difference between the fuel and inert salt. Note that, in contrast with the effect of the fuel pressure drop, the fuel inventory is increased by an increase

---

## Page 7

in the inert salt pressure drop. From the table, one can deduce that, if all the parameter changes producing reductions were employed, a reduction in heat exchanger fuel inventory of as much as 62% could be obtained over the reference design conditions. For the full-scale 1000 Mw(e) reactor system described in Ref. 1, this would mean a reduction in total system fuel inventory from approximately 1185 ft^3 to approximately 871 ft^3 for NaBF_4 and from about 1095 ft^3 to about 825 ft^3 for Flinak.

Fabrication costs for a tube bundle will depend primarily on the number of tubes in the bundle, because this determines the number of header welds required. Material costs will vary with tube length and the total tube cross-sectional area. For the same set of parameter changes employed above with respect to fuel inventory, one finds virtually no change in the number of tubes and, thus, essentially an unchanged fabrication cost. Tube length, from Table 1, is reduced by a factor of approximately 0.45. The smaller tube cross-sectional area contributes a further factor of 0.68, for an overall reduction factor of about 0.3, that is, a reduction in material weight of nearly 70%.

A substantial fraction of the above savings is predicated on the ability to increase the temperature difference between the fuel and inert salt from 100 to 150°F. Experience gained in the ANP Program with thermal stresses indicated that it is not difficult to assure a high degree of reliability and freedom from difficulties with thermal stresses if the temperature difference between the two fluid circuits does not exceed 100°F. However, with careful design it seems likely that the temperature difference might be increased to as much as 150°F without deleterious effects provided that both a thorough analysis and near full-scale tests could be carried out.

As can be shown from the equations in the analysis of this report for a given system and fluid temperature rise, the pumping power in either fluid circuit depends only on the salt properties and the pressure drop in that circuit, being linear in the pressure drop. Thus, for a given fuel and inert salt combination, the pumping power can be reduced only by reducing the pressure drop. For a given fuel and set of specified operating conditions, the pumping power can be reduced 10 to 20% by using Flinak in

---

## Page 8

place of NaBF\(_4\) in the secondary circuit. The savings in total heat exchanger pumping power range from 10 to 20%, depending only on the ratio of the inert salt pressure drop to the fuel pressure drop.

ANALYSIS

The analysis presented in this section is predicated on the use of smooth, round tubes on an equilateral triangular pitch with axial fluid flow outside the tubes. Conventional, well-established relationships were used for the various heat balance, convective heat transfer, and pressure drop equations employed. (Recent experiments with molten salt favor reducing the heat transfer coefficients about 15% from the values used here.)

Design Bases and Criteria

The analysis and parametric study presented in this report were carried out on the basis of a U-tube heat exchanger tube bundle having the tubes in an equilateral triangular pattern with the fuel salt flowing axially on the shell side and the inert salt (in the secondary circuit) in counterflow on the tube side as described in Ref. 1. A cross section of the exchanger configuration envisaged is shown in Fig. 1. However, as will be seen subsequently, the analysis is by no means limited to the particular configuration and conditions treated here but is applicable to a much wider range of problems.

The tubes were placed on an equilateral triangular pitch, rather than a square pitch, in order to increase the thickness of the fluid stream in the region between adjacent tubes because data from ANP heat exchanger tests had indicated that thin fluid ligaments between tubes lead to flow stratification and a loss in heat transfer performance. This effect was deduced from the curves in Figs. 2 and 3, which were obtained with ANP heat exchangers.2

The tube spacers, consisting of "combs" of flattened wire, employed in the ANP heat exchangers could be used with the equilateral triangular spacing considered here. That approach would yield an increase in pressure drop by a factor of about 1.5 over that for the ideal case with no spacers. It seems likely that spiral wire spacers would lead to an

---

## Page 9

Fig. 1. Tube Bundle for One of the Six Fuel-to-Inert Salt Heat Exchangers Employed in Parallel in the Conceptual Design of Ref. 1 for a 2200 Mw(t) Reactor.

---

## Page 10

Fig. 2. The Heat-Transfer Characteristics of a Molten Salt When Flowing Inside Round Tubes (Yarosh, Ref. 2).

Fig. 3. The Heat-Transfer Characteristics of a Molten Salt Flowing on the Shell Side of Twelve Different Z-Tube Heat Exchangers Tested in Six Different Systems (Yarosh, Ref. 2).

---

## Page 11

increase in pressure drop somewhat less than this and they might also have a somewhat more favorable effect on the heat transfer coefficient, but no clear-cut data are available. A definitive answer to these questions would require testing of the exact geometry of the heat exchanger matrix contemplated.

Similarly, the effects of various types of surface roughness designed to increase the heat transfer coefficient, in fact, are very difficult to predict and will also require tests of the exact geometry contemplated in order to determine the extent to which the heat transfer coefficient is improved at the expense of an increase in pressure drop. Because it appears that surface roughness frequently has not paid important dividends for cases of the type of interest here, and because of the uncertainties involved, it was decided to conduct the analysis assuming bare, smooth tubes with no allowances for spacers. Inclusion of the latter would increase the fuel pressure drop by around 30 to 50%, but should also increase the heat transfer coefficient somewhat so that, with an equilateral triangular tube pattern, the shell-side heat transfer coefficient might well be higher than for the corresponding circular passages inside the round tubes.

Derivation of Heat Exchanger Equations

We assume that the heat exchanger tube bundle is composed of round, smooth tubes with axial fluid flow outside the tubes. We neglect entrance effects and the shell-side pressure drop associated with the tube spacers. Nomenclature for the analysis is given in Table 2.

Heat Balances

The axial heat transport is given in terms of the mass flows, fluid temperature changes, and exchanger geometry by

\[
Q = G_s A_s C_{ps} \delta T_s
\]

and

---

## Page 12

Table 2. Nomenclature

<table>
  <tr>
    <th>Symbol</th>
    <th>Meaning</th>
    <th>Units</th>
  </tr>
  <tr>
    <td>A</td>
    <td>Axial flow area</td>
    <td>ft<sup>2</sup></td>
  </tr>
  <tr>
    <td>C<sub>p</sub></td>
    <td>Specific heat</td>
    <td>Btu/lb<sub>m</sub>·F</td>
  </tr>
  <tr>
    <td>D</td>
    <td>Diameter</td>
    <td>ft</td>
  </tr>
  <tr>
    <td>f</td>
    <td>Blasius friction factor</td>
    <td></td>
  </tr>
  <tr>
    <td>G</td>
    <td>Mass velocity</td>
    <td>lb<sub>m</sub>/hr·ft<sup>2</sup></td>
  </tr>
  <tr>
    <td>g<sub>c</sub></td>
    <td>Dimensional conversion constant</td>
    <td>lb<sub>m</sub>ft/lbf·hr<sup>2</sup> (4.170 × 10<sup>8</sup>)</td>
  </tr>
  <tr>
    <td>h</td>
    <td>Heat transfer coefficient</td>
    <td>Btu/hr·ft<sup>2</sup>·F</td>
  </tr>
  <tr>
    <td>k</td>
    <td>Thermal conductivity</td>
    <td>Btu/hr·ft·F</td>
  </tr>
  <tr>
    <td>L</td>
    <td>Tube length</td>
    <td>ft</td>
  </tr>
  <tr>
    <td>N</td>
    <td>Number of tubes</td>
    <td></td>
  </tr>
  <tr>
    <td>ΔP</td>
    <td>Pressure difference</td>
    <td>lb<sub>f</sub>/ft<sup>2</sup></td>
  </tr>
  <tr>
    <td>Q</td>
    <td>Heat transfer rate</td>
    <td>Btu/hr</td>
  </tr>
  <tr>
    <td>S<sub>1</sub> - S<sub>5</sub></td>
    <td>Shell-side coefficients and exponents</td>
    <td></td>
  </tr>
  <tr>
    <td>T<sub>1</sub> - T<sub>5</sub></td>
    <td>Tube-side coefficients and exponents</td>
    <td></td>
  </tr>
  <tr>
    <td>ΔT</td>
    <td>Film temperature difference</td>
    <td>F degrees</td>
  </tr>
  <tr>
    <td>δT</td>
    <td>Fluid axial temperature difference</td>
    <td>F degrees</td>
  </tr>
  <tr>
    <td>t</td>
    <td>Thickness</td>
    <td>ft</td>
  </tr>
  <tr>
    <td>μ</td>
    <td>Viscosity</td>
    <td>lb<sub>m</sub>/hr·ft</td>
  </tr>
  <tr>
    <td>ρ</td>
    <td>Density</td>
    <td>lb<sub>m</sub>/ft<sup>3</sup></td>
  </tr>
  <tr>
    <th colspan="3">Subscripts</th>
  </tr>
  <tr>
    <td>m</td>
    <td>Mean</td>
    <td></td>
  </tr>
  <tr>
    <td>o</td>
    <td>Outside</td>
    <td></td>
  </tr>
  <tr>
    <td>s</td>
    <td>Shell side</td>
    <td></td>
  </tr>
  <tr>
    <td>t</td>
    <td>Tube side</td>
    <td></td>
  </tr>
  <tr>
    <td>w</td>
    <td>Tube wall</td>
    <td></td>
  </tr>
</table>

---

## Page 13

\[
Q = G_{t4} \frac{\pi}{4} D_t^2 N_C p_t \frac{\delta T_t}{t_t} .
\] (2)

The radial heat transport by convection and conduction through the two fluid films and the tube wall, respectively, is given by

\[
Q = h_s \pi D_o L N \Delta T_s ,
\] (3)

\[
Q = h_t \pi D_t L N \Delta T_t ,
\] (4)

and

\[
Q = k_w \pi D_m L N \Delta T_w / t_w .
\] (5)

**Convective Heat Transfer**

The convective heat transfer relations employed here are those of Sieder and Tate\(^3\) for laminar flow, and Colburn\(^4\) for turbulent flow. Both relations may be expressed in the form given by Eqs. 6 and 7, where the several coefficients and exponents are determined from Table 3 according to the flow regime.

\[
\frac{h_s D_s}{k_s} = S_1 \left( \frac{L}{D_s} \right)^{-S_2} \left( \frac{G_s D_s}{\mu_s} \right)^{S_3} \left( \frac{C_{ps} \mu_s}{k_s} \right)^{1/3}
\] (6)

\[
\frac{h_t D_t}{k_t} = T_1 \left( \frac{L}{D_t} \right)^{-T_2} \left( \frac{G_t D_t}{\mu_t} \right)^{T_3} \left( \frac{C_{pt} \mu_t}{k_t} \right)^{1/3}
\] (7)

**Temperature Difference Between Fluids**

The overall temperature difference, \( \Delta T \), between the two fluids is given by the summation of the temperature differences through the two fluid films and the tube wall,

\[
\Delta T = \Delta T_s + \Delta T_w + \Delta T_t .
\] (8)

---

## Page 14

Table 3. Coefficients and Exponents Used in Convective Heat Transfer and Friction Factor Equations

<table>
  <tr>
    <th></th>
    <th>S<sub>1</sub></th>
    <th>S<sub>2</sub></th>
    <th>S<sub>3</sub></th>
    <th>S<sub>4</sub></th>
    <th>S<sub>5</sub></th>
  </tr>
  <tr>
    <th colspan="6">Outside tubes (shell side)</th>
  </tr>
  <tr>
    <td>Laminar flow</td>
    <td>4/3\sqrt{10}</td>
    <td>1/3</td>
    <td>1/3</td>
    <td>64</td>
    <td>1</td>
  </tr>
  <tr>
    <td>Turbulent flow</td>
    <td>0.032</td>
    <td>0</td>
    <td>4/5</td>
    <td>0.256</td>
    <td>1/5</td>
  </tr>
  <tr>
    <td></td>
    <td>T<sub>1</sub></td>
    <td>T<sub>2</sub></td>
    <td>T<sub>3</sub></td>
    <td>T<sub>4</sub></td>
    <td>T<sub>5</sub></td>
  </tr>
  <tr>
    <th colspan="6">Inside tubes (tube side)</th>
  </tr>
  <tr>
    <td>Laminar flow</td>
    <td>4/3\sqrt{10}</td>
    <td>1/3</td>
    <td>1/3</td>
    <td>64</td>
    <td>1</td>
  </tr>
  <tr>
    <td>Turbulent flow</td>
    <td>0.023</td>
    <td>0</td>
    <td>4/5</td>
    <td>0.184</td>
    <td>1/5</td>
  </tr>
</table>

Note: The coefficient S<sub>1</sub> for turbulent flow is obtained from Ref. 5.

Pressure Drops

The pressure drop on the shell side is given by the Blasius relation,

\[
\Delta P_s = f_s \frac{L}{D_s} \frac{G_s^2}{2 g_c \rho_s}
\] (9a)

where the friction factor is defined, in terms of the shell-side Reynolds number, by

\[
f_s = S_4 \left( \frac{G_s D_s}{\mu_s} \right)^{-S_5}
\] (9b)

Similarly, the tube-side pressure drop is determined from

\[
\Delta P_t = f_{tD_t} \frac{L}{D_t} \frac{G_t^2}{2 g_c \rho_t}
\] (10a)

and

---

## Page 15

\[
f_t = T_4 \left( \frac{G_t D_t}{\mu_t} \right)^{-T_5}
\] (10b)

The coefficients and exponents appearing in the expressions for the friction factors also are determined from Table 2 according to the flow regime.

Shell-Side Equivalent Diameter

The equivalent diameter of the shell-side flow passage is determined from the definition,

\[
D_s = \frac{4A_s}{\pi D_o N}
\] (11)

Solution of the Equations

Let us take as input parameters (independent variables) the total heat transport, the pressure drops on the shell and tube-sides, the tube size, the temperature changes in the two fluid streams, and the overall temperature difference between the fluids. Then, the foregoing set of 11 equations is just sufficient to determine the two mass flows, the equivalent diameter and flow area on the shell side, the overall length and number of tubes in the bundle, the three transverse temperature differences, and the two heat transfer coefficients, 11 dependent variables in all.

Reduction to a Single Equation

Let us now eliminate the friction factors between Eqs. 9a and 9b and between Eqs. 10a and 10b. Rewriting the remaining equations with only known quantities on their right hand sides then yields

\[
G_s A_s = C_1 = \frac{Q}{C_{ps} 8T_s}
\] (12)

\[
G_t N = C_2 = \frac{Q}{\frac{\pi D_t^2 C_{pt}}{4} 8T_t}
\] (13)

---

## Page 16

\[
h_s \text{LNAT}_s = C_3 = \frac{Q}{\pi D_o} ,
\]
(14)

\[
h_t \text{LNAT}_t = C_4 = \frac{Q}{\pi D_t} ,
\]
(15)

\[
\text{LNAT}_w = C_5 = \frac{Q t_w}{\pi D_m k_w} ,
\]
(16)

\[
h_s^{1-S_2-S_3} L^{S_2} G_s^{S_3} = C_6 = S_1 \left( C_{ps} k_s^2 \right)^{1/3} \frac{1}{\mu_s^{1/3-S_3}} ,
\]
(17)

\[
h_t^{T_2G_t-T_3} = C_7 = T_1 \left( C_{pt} k_t^2 \right)^{1/3} \frac{1}{\mu_t^{1/3-T_3}} D_t^{-1+T_2+T_3} ,
\]
(18)

\[
\Delta T_s + \Delta T_w + \Delta T_t = C_8 = \Delta T ,
\]
(19)

\[
G_s^{2-S_5} D_s^{-1-S_5} L = C_9 = \frac{2 g_c^0 \Delta P_s}{S_4 \mu_s^{S_5}} ,
\]
(20)

\[
G_t^{2-T_5} L = C_{10} = \frac{2 g_c^0 \Delta P_t D_t^{1+T_5}}{T_4 \mu_t^{T_5}} ,
\]
(21)

and

\[
A_s N^{-1} D_s^{-1} = C_{11} = \frac{\pi}{4} D_o .
\]
(22)

The coefficients \( C_1 \) through \( C_{11} \) are defined by the groupings of input parameters appearing on the extreme right of each multiple equation.

We now reduce the above set of 11 equations to the following single equation in tube-side mass flow,

\[
G_t^{E_1} + C_{20} G_t^{E_2} + C_{21} G_t^{E_3} - C_{19} = 0 .
\]
(23)

---

## Page 17

The coefficients and exponents appearing in Eq. 23 are, in general, rather complex combinations of the coefficients C_1 through C_{11} and the various coefficients and exponents obtained from Table 3. Details of the elimination process will not be presented here but are available in Appendix A.

Equation 23 may be solved for the tube-side mass flow rate by an iterative process, following which the remaining dependent variables may be determined by a series of back-substitutions.

In any iterative process, the speed of convergence, in fact, perhaps convergence at all, depends on having a good first estimate of the value of the variable being sought. Empirically, the following equation was found to give a good initial estimate for the value of the tube-side mass flow rate.

\[
G_t = 0.9 \left[ \frac{C_{19}}{C_{20} + C_{21}} \right]^{1/E_2}
\]

Equation 24 was tested on a wide variety of input parameters and, in most cases, gave an initial value for the tube side flow within 2% of the final iterated value.

Computer Solution

Because of the obvious tedium, and the attendant error-proneness, involved in any sort of desk calculator solution of the above equations, a FORTRAN program was prepared for use on the Call-A-Computer (CAC) time-sharing system. Details of the program operation may be found in the appendices. In particular, a computer-prepared printout of the complete program is presented in Appendix B. Appendix C contains samples of program input and output, together with instructions for use of the program.

Extensions of the Analysis

Although the parametric study presented later in this report assumes an equilateral triangular tube pattern and fused salts in counterflow with equal temperature changes in the two streams, the basic analysis is not, in fact, so limited, as will be shown below.

---

## Page 18

Other Fluids

Equations 6 and 7 for the convective heat transfer coefficients, although applied in the parametric study only to fused salts, are actually applicable to any fluid having a relatively high Prandtl number. For liquids of very low Prandtl number, such as liquid metals, Eqs. 6 and 7 must be modified. For example, one could employ the Lubarsky-Kaufman relation\(^6\) for the Nusselt number in turbulent flow and the theoretical value of 4.36 in laminar flow. These changes involve only redefining the exponent on the Prandtl number in Eqs. 6 and 7 to be a variable rather than the present constant and extending Table 3.

Tube Patterns

The basic equations, 1 though 11, contain no reference to tube pattern, per se. The implication is that, for a given set of input parameters, the same solution set of dependent variables would be obtained for an equilateral triangular pattern as for, say, a square pattern. This, of course, involves the implicit assumption that the latter spacing is not such as to result in the performance deterioration observed in Figs. 1 and 2.

In order to determine tube spacing, one must employ an auxiliary relation such as Eq. 25,

\[
A_s = N(\sqrt{3}S^2/2 - \pi D_0^2/4)
\]

which defines the tube spacing in terms of the shell-side flow area, the number of tubes, and the tube OD for an equilateral triangular pattern.

Other Conditions

Although applied in the parametric study only to a counterflow heat exchanger with equal temperature changes in the two streams, the present analysis may be extended readily, both to parallel flow and to counterflow with unequal temperature changes, by the simple device of properly defining the overall temperature difference. The appropriate quantity is the log mean temperature difference (LMTD), defined by\(^7\)

---

## Page 19

\[
\text{IMTD} = \frac{\text{GTD} - \text{LTD}}{\log_e \frac{\text{GTD}}{\text{LTD}}}
\]

where GTD is the greater and LTD is the lesser of the two terminal temperature differences between the two streams. When the two temperature differences are equal, the IMTD becomes indeterminate and must be taken as equal to either of the two temperature differences. The existing computer program uses these definitions.

PARAMETRIC STUDY

In this study, the U-tube configuration of Fig. 1 was employed, with the fuel salt flowing axially around the tubes on the shell side and with the inert salt in counterflow inside the tubes. The heat load was kept fixed and equal to that for one of the six heat exchangers for a 2200 Mw(t) reference design reactor.1 The tube wall material was taken to be INCO 800 and the fuel employed was the lithium-beryllium-thorium-uranium fuel salt in current use for reference design purposes at the time of writing. Two different inert salts, NaBF4 and Flinak, were used in the secondary circuit. The physical properties of the materials used were taken from Refs. 7 and 8 as tabulated in Table 4. The temperature rise in the inert salt and the temperature drop in the fuel in traversing the heat exchanger were kept constant at 250°F.

With a temperature difference between the two fluid streams of 100°F, the heat exchanger characteristics were calculated for each of the two inert salts, using all combinations of three different shell side pressure drops, three different tube side pressure drops, and two different tube diameters. The results are given in Table 5. For one of the tube sizes, the effects of changing the temperature difference between the fluid streams to 125 and 150°F were then investigated for the same set of pressure drops and inert salts used previously. Table 6 summarizes the results from this set of calculations. The input parameter variations used in this study are summarized in Table 7.

---

## Page 20

Table 4. Reference Design Conditions and the Physical Properties at Design Temperatures for the Materials Used

Reference Design Condition
Fuel temperature in, °F 1300
Fuel temperature out, °F 1050
Inert salt in, °F 950
Inert salt out, °F 1200
Tube material INCO 800
Tube thermal conductivity, Btu/hr·ft·F 11.5
Tube OD, in. 0.375
Tube ID, in. 0.3190
Fuel pressure drop, psi 100
Inert salt pressure drop, psi 100

<table>
  <tr>
    <th>Physical Property</th>
    <th>Fluoroborate<sup>a</sup></th>
    <th>Flinak<sup>b</sup></th>
    <th>Fuel<sup>c</sup></th>
  </tr>
  <tr>
    <td>c<sub>p</sub>, Btu/lb·F</td>
    <td>0.36</td>
    <td>0.437</td>
    <td>0.325</td>
  </tr>
  <tr>
    <td>μ, lb/hr·ft</td>
    <td>1.95</td>
    <td>12.6</td>
    <td>23.5</td>
  </tr>
  <tr>
    <td>k, Btu/hr·ft·F</td>
    <td>0.266</td>
    <td>2.66</td>
    <td>0.58</td>
  </tr>
  <tr>
    <td>ρ, lb/ft<sup>3</sup></td>
    <td>119.0</td>
    <td>132.0</td>
    <td>208.0</td>
  </tr>
  <tr>
    <td>Pr</td>
    <td>2.64</td>
    <td>2.07</td>
    <td>13.1</td>
  </tr>
</table>

<sup>a</sup> 92% NaBF<sub>4</sub> + 8% NaF
<sup>b</sup> 11.5% NaF + 46.5% LiF + 42% KF
<sup>c</sup> 87% Li<sub>2</sub>BeF<sub>3</sub> + 12% ThF<sub>4</sub> + 1% UF<sub>4</sub>

---

## Page 21

<table>
  <tr>
    <th rowspan="2">Inert Salt</th>
    <th rowspan="2">Tube OD (in.)</th>
    <th rowspan="2">Tube ID (in.)</th>
    <th colspan="2">Pressure Drops</th>
    <th colspan="2">Fuel Side Equivalent Diameter (in.)</th>
    <th colspan="2">Tubes</th>
    <th colspan="2">Volumes</th>
    <th rowspan="2">Bundle Weight (lb) (10<sup>6</sup>)</th>
  </tr>
  <tr>
    <th>Fuel (psi)</th>
    <th>Salt (psi)</th>
    <th>Centerline Spacing (in.)</th>
    <th>Number</th>
    <th>Length (ft)</th>
    <th>Fuel (ft<sup>3</sup>)</th>
    <th>Salt (ft<sup>3</sup>)</th>
    <th>Tubes (ft<sup>3</sup>)</th>
  </tr>
  <tr>
    <td rowspan="7">NaBF<sub>4</sub></td>
    <td rowspan="7">0.3125</td>
    <td rowspan="7">0.2665</td>
    <td>100</td>
    <td>0.2823</td>
    <td>0.4306</td>
    <td>4944</td>
    <td>31.5</td>
    <td>74.9</td>
    <td>60.3</td>
    <td>22.6</td>
    <td>34757</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3221</td>
    <td>0.4264</td>
    <td>4219</td>
    <td>35.9</td>
    <td>82.5</td>
    <td>58.0</td>
    <td>21.7</td>
    <td>35998</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.3557</td>
    <td>0.4352</td>
    <td>3774</td>
    <td>38.7</td>
    <td>88.6</td>
    <td>56.6</td>
    <td>21.2</td>
    <td>36420</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.2466</td>
    <td>0.3981</td>
    <td>4806</td>
    <td>29.9</td>
    <td>60.4</td>
    <td>55.7</td>
    <td>20.9</td>
    <td>30275</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.2823</td>
    <td>0.4306</td>
    <td>4095</td>
    <td>33.6</td>
    <td>66.5</td>
    <td>53.3</td>
    <td>20.0</td>
    <td>30754</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3107</td>
    <td>0.4203</td>
    <td>3936</td>
    <td>36.0</td>
    <td>71.0</td>
    <td>51.9</td>
    <td>19.3</td>
    <td>31381</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.2241</td>
    <td>0.3900</td>
    <td>4716</td>
    <td>28.9</td>
    <td>52.1</td>
    <td>19.8</td>
    <td>18.9</td>
    <td>27634</td>
  </tr>
  <tr>
    <td rowspan="7">0.3750</td>
    <td rowspan="7">0.3190</td>
    <td rowspan="7">100</td>
    <td>100</td>
    <td>0.3124</td>
    <td>0.4306</td>
    <td>3250</td>
    <td>30.9</td>
    <td>60.9</td>
    <td>49.0</td>
    <td>18.4</td>
    <td>28226</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3582</td>
    <td>0.5088</td>
    <td>2986</td>
    <td>45.2</td>
    <td>106.5</td>
    <td>74.8</td>
    <td>28.6</td>
    <td>46238</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.4251</td>
    <td>0.5216</td>
    <td>2672</td>
    <td>49.3</td>
    <td>114.2</td>
    <td>73.1</td>
    <td>27.9</td>
    <td>47335</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.2947</td>
    <td>0.4773</td>
    <td>3401</td>
    <td>38.1</td>
    <td>78.2</td>
    <td>70.1</td>
    <td>27.3</td>
    <td>39417</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3774</td>
    <td>0.5038</td>
    <td>2902</td>
    <td>42.9</td>
    <td>89.0</td>
    <td>79.1</td>
    <td>26.4</td>
    <td>40991</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.3714</td>
    <td>0.5038</td>
    <td>2994</td>
    <td>46.7</td>
    <td>92.1</td>
    <td>67.3</td>
    <td>25.7</td>
    <td>40811</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.2678</td>
    <td>0.4876</td>
    <td>3343</td>
    <td>36.9</td>
    <td>67.7</td>
    <td>68.4</td>
    <td>26.1</td>
    <td>36064</td>
  </tr>
  <tr>
    <td rowspan="7">Flinak</td>
    <td rowspan="7">0.3125</td>
    <td rowspan="7">0.2665</td>
    <td>100</td>
    <td>0.2899</td>
    <td>0.4132</td>
    <td>4244</td>
    <td>28.1</td>
    <td>61.7</td>
    <td>48.4</td>
    <td>18.2</td>
    <td>28871</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3318</td>
    <td>0.4273</td>
    <td>3820</td>
    <td>32.1</td>
    <td>69.4</td>
    <td>47.5</td>
    <td>17.6</td>
    <td>30375</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.3652</td>
    <td>0.4383</td>
    <td>3434</td>
    <td>35.4</td>
    <td>75.6</td>
    <td>47.0</td>
    <td>17.6</td>
    <td>31291</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3328</td>
    <td>0.4204</td>
    <td>4026</td>
    <td>26.6</td>
    <td>46.2</td>
    <td>41.2</td>
    <td>16.6</td>
    <td>24622</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.2899</td>
    <td>0.4132</td>
    <td>3692</td>
    <td>30.2</td>
    <td>55.1</td>
    <td>43.2</td>
    <td>16.2</td>
    <td>25770</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.3190</td>
    <td>0.4231</td>
    <td>3316</td>
    <td>33.2</td>
    <td>59.9</td>
    <td>42.7</td>
    <td>16.0</td>
    <td>26584</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.2301</td>
    <td>0.3921</td>
    <td>4206</td>
    <td>25.1</td>
    <td>42.0</td>
    <td>41.5</td>
    <td>15.6</td>
    <td>22485</td>
  </tr>
  <tr>
    <td rowspan="7">0.3750</td>
    <td rowspan="7">0.3190</td>
    <td rowspan="7">100</td>
    <td>100</td>
    <td>0.3464</td>
    <td>0.4953</td>
    <td>3153</td>
    <td>35.9</td>
    <td>80.3</td>
    <td>62.9</td>
    <td>24.0</td>
    <td>37771</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3966</td>
    <td>0.5122</td>
    <td>2711</td>
    <td>41.1</td>
    <td>90.4</td>
    <td>61.5</td>
    <td>23.6</td>
    <td>39493</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3655</td>
    <td>0.4553</td>
    <td>2547</td>
    <td>45.9</td>
    <td>91.4</td>
    <td>62.2</td>
    <td>24.6</td>
    <td>40692</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3026</td>
    <td>0.4801</td>
    <td>3055</td>
    <td>34.0</td>
    <td>64.2</td>
    <td>57.6</td>
    <td>22.0</td>
    <td>32647</td>
  </tr>
  <tr>
    <td>150</td>
    <td>0.3464</td>
    <td>0.4953</td>
    <td>2624</td>
    <td>38.8</td>
    <td>72.1</td>
    <td>56.4</td>
    <td>21.6</td>
    <td>33888</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.3813</td>
    <td>0.5072</td>
    <td>2358</td>
    <td>42.6</td>
    <td>78.4</td>
    <td>55.5</td>
    <td>20.8</td>
    <td>34969</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.3148</td>
    <td>0.4843</td>
    <td>2569</td>
    <td>37.3</td>
    <td>61.6</td>
    <td>53.1</td>
    <td>20.3</td>
    <td>30616</td>
  </tr>
  <tr>
    <td>200</td>
    <td>0.2464</td>
    <td>0.4953</td>
    <td>2307</td>
    <td>41.0</td>
    <td>66.9</td>
    <td>52.4</td>
    <td>20.0</td>
    <td>31479</td>
  </tr>
</table>

---

## Page 22

<table>
  <tr>
    <th colspan="2">Mass Flows</th>
    <th colspan="2">Flow Velocities</th>
    <th colspan="2">Reynolds Numbers</th>
    <th colspan="2">Pumping Power</th>
    <th colspan="2">Temperature Drops</th>
  </tr>
  <tr>
    <th>Fuel (lb/hr-ft<sup>2</sup>)</th>
    <th>Salt (10<sup>6</sup> × lb/hr-ft<sup>2</sup>)</th>
    <th>Ratio Fuel/Salt</th>
    <th>Fuel (ft/sec)</th>
    <th>Salt (ft/sec)</th>
    <th>Fuel</th>
    <th>Salt</th>
    <th>Fuel (hp)</th>
    <th>Salt (hp)</th>
    <th>Film (°F)</th>
    <th>Wall (°F)</th>
    <th>Film (°F)</th>
  </tr>
  <tr><td>6.497</td><td>7.263</td><td>1.1179</td><td>8.7</td><td>17.0</td><td>6504</td><td>82720</td><td>540</td><td>850</td><td>47.0</td><td>17.7</td><td>35.2</td></tr>
  <tr><td>6.652</td><td>8.512</td><td>1.2797</td><td>8.9</td><td>19.9</td><td>7623</td><td>96947</td><td>540</td><td>1275</td><td>49.3</td><td>18.4</td><td>32.3</td></tr>
  <tr><td>6.757</td><td>9.517</td><td>1.4084</td><td>9.0</td><td>22.2</td><td>8522</td><td>108383</td><td>540</td><td>1700</td><td>50.9</td><td>18.9</td><td>30.3</td></tr>
  <tr><td>7.652</td><td>7.473</td><td>0.9766</td><td>10.2</td><td>17.4</td><td>6692</td><td>85109</td><td>811</td><td>850</td><td>43.5</td><td>19.2</td><td>37.3</td></tr>
  <tr><td>7.845</td><td>8.270</td><td>1.0770</td><td>10.2</td><td>17.2</td><td>7593</td><td>80209</td><td>811</td><td>1275</td><td>45.7</td><td>20.6</td><td>34.3</td></tr>
  <tr><td>7.976</td><td>8.613</td><td>1.2304</td><td>10.7</td><td>22.9</td><td>8788</td><td>111764</td><td>811</td><td>1700</td><td>47.2</td><td>20.6</td><td>32.2</td></tr>
  <tr><td>8.582</td><td>7.615</td><td>0.8873</td><td>11.5</td><td>17.8</td><td>6819</td><td>86722</td><td>1081</td><td>850</td><td>41.0</td><td>20.2</td><td>38.7</td></tr>
  <tr><td>8.806</td><td>8.944</td><td>1.0157</td><td>11.8</td><td>20.9</td><td>8009</td><td>101866</td><td>1081</td><td>1275</td><td>43.2</td><td>21.2</td><td>35.6</td></tr>
  <tr><td>8.929</td><td>10.015</td><td>1.1270</td><td>12.0</td><td>22.4</td><td>8569</td><td>111688</td><td>1081</td><td>1700</td><td>44.1</td><td>22.0</td><td>33.2</td></tr>
  <tr><td>8.003</td><td>7.566</td><td>1.1390</td><td>8.6</td><td>16.0</td><td>7768</td><td>10500</td><td>540</td><td>150</td><td>45.7</td><td>20.0</td><td>34.3</td></tr>
  <tr><td>6.553</td><td>8.394</td><td>1.2809</td><td>8.8</td><td>19.6</td><td>8975</td><td>114428</td><td>540</td><td>1275</td><td>47.8</td><td>20.8</td><td>31.4</td></tr>
  <tr><td>6.654</td><td>9.381</td><td>1.4099</td><td>8.9</td><td>21.9</td><td>10030</td><td>127856</td><td>540</td><td>1700</td><td>49.3</td><td>21.3</td><td>29.4</td></tr>
  <tr><td>7.394</td><td>7.074</td><td>0.9771</td><td>10.2</td><td>17.2</td><td>7976</td><td>81100</td><td>811</td><td>850</td><td>42.2</td><td>21.4</td><td>36.2</td></tr>
  <tr><td>7.719</td><td>6.638</td><td>1.1900</td><td>10.3</td><td>20.2</td><td>9235</td><td>117752</td><td>811</td><td>1275</td><td>44.2</td><td>22.5</td><td>33.2</td></tr>
  <tr><td>7.845</td><td>9.662</td><td>1.2316</td><td>10.5</td><td>22.6</td><td>10330</td><td>131713</td><td>811</td><td>1700</td><td>45.7</td><td>23.1</td><td>31.2</td></tr>
  <tr><td>8.443</td><td>7.498</td><td>0.8882</td><td>11.3</td><td>17.5</td><td>8017</td><td>102221</td><td>1081</td><td>850</td><td>39.7</td><td>22.7</td><td>37.6</td></tr>
  <tr><td>8.618</td><td>8.022</td><td>1.1216</td><td>11.6</td><td>20.6</td><td>9111</td><td>108311</td><td>1081</td><td>1275</td><td>41.7</td><td>23.1</td><td>34.5</td></tr>
  <tr><td>8.806</td><td>8.852</td><td>1.1900</td><td>11.8</td><td>23.0</td><td>10533</td><td>134301</td><td>1081</td><td>1700</td><td>43.2</td><td>24.6</td><td>32.4</td></tr>
  <tr><td>7.040</td><td>6.658</td><td>0.9456</td><td>9.4</td><td>14.0</td><td>7237</td><td>11724</td><td>540</td><td>631</td><td>55.2</td><td>22.1</td><td>27.7</td></tr>
  <tr><td>7.155</td><td>7.745</td><td>1.0824</td><td>9.6</td><td>16.3</td><td>8415</td><td>12651</td><td>540</td><td>947</td><td>57.0</td><td>22.5</td><td>20.5</td></tr>
  <tr><td>7.222</td><td>8.166</td><td>1.1274</td><td>9.7</td><td>17.6</td><td>8586</td><td>12865</td><td>540</td><td>1263</td><td>58.5</td><td>22.9</td><td>20.0</td></tr>
  <tr><td>8.330</td><td>8.881</td><td>0.8261</td><td>11.4</td><td>14.5</td><td>7480</td><td>12128</td><td>811</td><td>631</td><td>51.5</td><td>26.2</td><td>24.3</td></tr>
  <tr><td>8.474</td><td>8.014</td><td>0.9456</td><td>11.3</td><td>16.9</td><td>8711</td><td>14124</td><td>811</td><td>947</td><td>53.3</td><td>24.7</td><td>21.9</td></tr>
  <tr><td>8.572</td><td>8.921</td><td>1.0408</td><td>11.4</td><td>18.8</td><td>9697</td><td>13724</td><td>811</td><td>1263</td><td>54.6</td><td>25.1</td><td>20.4</td></tr>
  <tr><td>9.372</td><td>8.039</td><td>0.8591</td><td>12.2</td><td>17.4</td><td>8914</td><td>12811</td><td>1081</td><td>947</td><td>48.6</td><td>25.2</td><td>22.3</td></tr>
  <tr><td>9.541</td><td>8.197</td><td>0.8591</td><td>12.7</td><td>17.2</td><td>8910</td><td>14448</td><td>1081</td><td>947</td><td>50.7</td><td>26.4</td><td>22.9</td></tr>
  <tr><td>9.655</td><td>9.130</td><td>0.9456</td><td>12.9</td><td>19.2</td><td>9924</td><td>16092</td><td>1081</td><td>1263</td><td>51.9</td><td>26.7</td><td>21.4</td></tr>
  <tr><td>6.918</td><td>6.548</td><td>0.9466</td><td>9.2</td><td>13.8</td><td>8499</td><td>13815</td><td>540</td><td>631</td><td>53.3</td><td>24.7</td><td>22.0</td></tr>
  <tr><td>7.059</td><td>7.646</td><td>1.0831</td><td>9.4</td><td>16.0</td><td>8980</td><td>12600</td><td>540</td><td>947</td><td>55.0</td><td>25.0</td><td>21.8</td></tr>
  <tr><td>8.003</td><td>7.471</td><td>1.1926</td><td>9.5</td><td>17.0</td><td>10994</td><td>17872</td><td>540</td><td>1263</td><td>56.2</td><td>25.4</td><td>18.4</td></tr>
  <tr><td>8.173</td><td>6.758</td><td>0.8269</td><td>10.9</td><td>14.2</td><td>8771</td><td>14228</td><td>811</td><td>631</td><td>49.6</td><td>27.0</td><td>23.4</td></tr>
  <tr><td>8.312</td><td>7.868</td><td>0.9466</td><td>11.1</td><td>16.6</td><td>10111</td><td>16599</td><td>811</td><td>947</td><td>51.3</td><td>27.6</td><td>21.1</td></tr>
  <tr><td>8.405</td><td>8.107</td><td>1.0128</td><td>11.2</td><td>17.6</td><td>11156</td><td>17575</td><td>811</td><td>1263</td><td>52.3</td><td>27.7</td><td>20.6</td></tr>
  <tr><td>8.184</td><td>9.900</td><td>0.7913</td><td>12.3</td><td>14.3</td><td>8956</td><td>14598</td><td>1081</td><td>947</td><td>47.0</td><td>28.6</td><td>24.4</td></tr>
  <tr><td>9.347</td><td>8.039</td><td>0.8600</td><td>12.5</td><td>16.9</td><td>10433</td><td>14360</td><td>1081</td><td>947</td><td>48.7</td><td>29.3</td><td>22.1</td></tr>
  <tr><td>9.457</td><td>8.952</td><td>0.9466</td><td>12.6</td><td>18.8</td><td>11618</td><td>18886</td><td>1081</td><td>1263</td><td>49.8</td><td>29.7</td><td>20.5</td></tr>
</table>

---

## Page 23

Table 6. Effects of Choice of Temperature Change in the Intermediate Heat Exchangers for a Full-

<table>
  <tr>
    <th rowspan="2">ΔT (°F)</th>
    <th rowspan="2">Inert Salt</th>
    <th colspan="2">Pressure Drops</th>
    <th colspan="2">Fuel Side Equivalent Diameter (in.)</th>
    <th colspan="2">Tubes</th>
    <th colspan="2">Volumes</th>
    <th colspan="2">Bundle Weight (lb)</th>
    <th colspan="2">Fuel (10<sup>6</sup> × lb/hr-ft<sup>2</sup>)</th>
  </tr>
  <tr>
    <th>Fuel (psi)</th>
    <th>Salt (psi)</th>
    <th>Centerline Spacing (in.)</th>
    <th>Number</th>
    <th>Length (ft)</th>
    <th>Fuel (ft<sup>3</sup>)</th>
    <th>Salt (ft<sup>3</sup>)</th>
    <th>Tubes (ft<sup>3</sup>)</th>
    <th>Weight</th>
    <th>Bundle Weight</th>
    <th>Fuel</th>
  </tr>
  <tr>
    <td rowspan="4">125</td>
    <td>NaBF<sub>4</sub></td>
    <td>100</td>
    <td>100</td>
    <td>0.2823</td>
    <td>0.4106</td>
    <td>4456</td>
    <td>26.1</td>
    <td>56.0</td>
    <td>45.1</td>
    <td>16.9</td>
    <td>25980</td>
    <td>7.209</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.3231</td>
    <td>0.4244</td>
    <td>3803</td>
    <td>29.4</td>
    <td>61.7</td>
    <td>43.4</td>
    <td>16.3</td>
    <td>26630</td>
    <td>7.379</td>
  </tr>
  <tr>
    <td></td>
    <td>200</td>
    <td>0.3597</td>
    <td>0.4352</td>
    <td>3403</td>
    <td>32.1</td>
    <td>66.3</td>
    <td>42.3</td>
    <td>15.9</td>
    <td>27258</td>
    <td>7.494</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.2466</td>
    <td>0.3981</td>
    <td>4334</td>
    <td>24.8</td>
    <td>45.2</td>
    <td>41.7</td>
    <td>15.6</td>
    <td>22666</td>
    <td>8.486</td>
  </tr>
  <tr>
    <td rowspan="4">150</td>
    <td>NaBF<sub>4</sub></td>
    <td>100</td>
    <td>0.2823</td>
    <td>0.4106</td>
    <td>3074</td>
    <td>27.9</td>
    <td>54.0</td>
    <td>40.0</td>
    <td>14.6</td>
    <td>23445</td>
    <td>8.197</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.3107</td>
    <td>0.4203</td>
    <td>3302</td>
    <td>30.4</td>
    <td>53.2</td>
    <td>38.9</td>
    <td>14.6</td>
    <td>23456</td>
    <td>8.840</td>
  </tr>
  <tr>
    <td></td>
    <td>200</td>
    <td>0.2241</td>
    <td>0.3900</td>
    <td>4255</td>
    <td>24.0</td>
    <td>39.0</td>
    <td>36.9</td>
    <td>14.8</td>
    <td>20713</td>
    <td>9.513</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.2565</td>
    <td>0.4016</td>
    <td>3624</td>
    <td>27.0</td>
    <td>42.7</td>
    <td>37.9</td>
    <td>14.2</td>
    <td>20942</td>
    <td>9.758</td>
  </tr>
  <tr>
    <td rowspan="4">200</td>
    <td>NaBF<sub>4</sub></td>
    <td>100</td>
    <td>0.2823</td>
    <td>0.4106</td>
    <td>3074</td>
    <td>27.9</td>
    <td>54.0</td>
    <td>40.0</td>
    <td>14.6</td>
    <td>23445</td>
    <td>8.197</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.3107</td>
    <td>0.4203</td>
    <td>3302</td>
    <td>30.4</td>
    <td>53.2</td>
    <td>38.9</td>
    <td>14.6</td>
    <td>23456</td>
    <td>8.840</td>
  </tr>
  <tr>
    <td></td>
    <td>200</td>
    <td>0.2241</td>
    <td>0.3900</td>
    <td>4255</td>
    <td>24.0</td>
    <td>39.0</td>
    <td>36.9</td>
    <td>14.8</td>
    <td>20713</td>
    <td>9.513</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.2565</td>
    <td>0.4016</td>
    <td>3624</td>
    <td>27.0</td>
    <td>42.7</td>
    <td>37.9</td>
    <td>14.2</td>
    <td>20942</td>
    <td>9.758</td>
  </tr>
  <tr>
    <td rowspan="4">Flinak</td>
    <td>100</td>
    <td>0.2823</td>
    <td>0.4106</td>
    <td>3074</td>
    <td>27.9</td>
    <td>54.0</td>
    <td>40.0</td>
    <td>14.6</td>
    <td>23445</td>
    <td>8.197</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.3107</td>
    <td>0.4203</td>
    <td>3302</td>
    <td>30.4</td>
    <td>53.2</td>
    <td>38.9</td>
    <td>14.6</td>
    <td>23456</td>
    <td>8.840</td>
  </tr>
  <tr>
    <td></td>
    <td>200</td>
    <td>0.2241</td>
    <td>0.3900</td>
    <td>4255</td>
    <td>24.0</td>
    <td>39.0</td>
    <td>36.9</td>
    <td>14.8</td>
    <td>20713</td>
    <td>9.513</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.2565</td>
    <td>0.4016</td>
    <td>3624</td>
    <td>27.0</td>
    <td>42.7</td>
    <td>37.9</td>
    <td>14.2</td>
    <td>20942</td>
    <td>9.758</td>
  </tr>
  <tr>
    <td rowspan="4">150</td>
    <td>NaBF<sub>4</sub></td>
    <td>100</td>
    <td>0.2823</td>
    <td>0.4106</td>
    <td>3074</td>
    <td>27.9</td>
    <td>54.0</td>
    <td>40.0</td>
    <td>14.6</td>
    <td>23445</td>
    <td>8.197</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.3107</td>
    <td>0.4203</td>
    <td>3302</td>
    <td>30.4</td>
    <td>53.2</td>
    <td>38.9</td>
    <td>14.6</td>
    <td>23456</td>
    <td>8.840</td>
  </tr>
  <tr>
    <td></td>
    <td>200</td>
    <td>0.2241</td>
    <td>0.3900</td>
    <td>4255</td>
    <td>24.0</td>
    <td>39.0</td>
    <td>36.9</td>
    <td>14.8</td>
    <td>20713</td>
    <td>9.513</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.2565</td>
    <td>0.4016</td>
    <td>3624</td>
    <td>27.0</td>
    <td>42.7</td>
    <td>37.9</td>
    <td>14.2</td>
    <td>20942</td>
    <td>9.758</td>
  </tr>
  <tr>
    <td rowspan="4">Flinak</td>
    <td>100</td>
    <td>0.2823</td>
    <td>0.4106</td>
    <td>3074</td>
    <td>27.9</td>
    <td>54.0</td>
    <td>40.0</td>
    <td>14.6</td>
    <td>23445</td>
    <td>8.197</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.3107</td>
    <td>0.4203</td>
    <td>3302</td>
    <td>30.4</td>
    <td>53.2</td>
    <td>38.9</td>
    <td>14.6</td>
    <td>23456</td>
    <td>8.840</td>
  </tr>
  <tr>
    <td></td>
    <td>200</td>
    <td>0.2241</td>
    <td>0.3900</td>
    <td>4255</td>
    <td>24.0</td>
    <td>39.0</td>
    <td>36.9</td>
    <td>14.8</td>
    <td>20713</td>
    <td>9.513</td>
  </tr>
  <tr>
    <td></td>
    <td>150</td>
    <td>0.2565</td>
    <td>0.4016</td>
    <td>3624</td>
    <td>27.0</td>
    <td>42.7</td>
    <td>37.9</td>
    <td>14.2</td>
    <td>20942</td>
    <td>9.758</td>
  </tr>
</table>

---

## Page 24

<table>
  <tr>
    <th rowspan="2">Mass Flows</th>
    <th colspan="2">Flow Velocities</th>
    <th colspan="2">Reynolds Numbers</th>
    <th colspan="2">Pumping Power</th>
    <th colspan="3">Temperature Drops</th>
  </tr>
  <tr>
    <th>Fuel (ft/sec)</th>
    <th>Salt (ft/sec)</th>
    <th>Fuel</th>
    <th>Salt</th>
    <th>Fuel (hp)</th>
    <th>Salt (hp)</th>
    <th>Film Fuel Side (°F)</th>
    <th>Wall (°F)</th>
    <th>Film Salt Side (°F)</th>
  </tr>
  <tr>
    <td>8.099</td>
    <td>1.1179</td>
    <td>9.6</td>
    <td>18.8</td>
    <td>7216</td>
    <td>91781</td>
    <td>540</td>
    <td>850</td>
    <td>57.9</td>
    <td>23.7</td>
    <td>43.4</td>
  </tr>
  <tr>
    <td>9.442</td>
    <td>1.2797</td>
    <td>9.9</td>
    <td>22.0</td>
    <td>8425</td>
    <td>107536</td>
    <td>540</td>
    <td>1275</td>
    <td>60.6</td>
    <td>24.6</td>
    <td>39.7</td>
  </tr>
  <tr>
    <td>10.554</td>
    <td>1.4084</td>
    <td>10.0</td>
    <td>24.6</td>
    <td>9451</td>
    <td>120200</td>
    <td>540</td>
    <td>1700</td>
    <td>62.6</td>
    <td>25.2</td>
    <td>37.2</td>
  </tr>
  <tr>
    <td>8.287</td>
    <td>0.9766</td>
    <td>11.3</td>
    <td>19.3</td>
    <td>7421</td>
    <td>94277</td>
    <td>811</td>
    <td>850</td>
    <td>53.5</td>
    <td>22.6</td>
    <td>45.9</td>
  </tr>
  <tr>
    <td>9.722</td>
    <td>1.1179</td>
    <td>11.6</td>
    <td>22.7</td>
    <td>8702</td>
    <td>112720</td>
    <td>811</td>
    <td>1275</td>
    <td>60.2</td>
    <td>26.7</td>
    <td>32.7</td>
  </tr>
  <tr>
    <td>10.876</td>
    <td>1.2304</td>
    <td>11.8</td>
    <td>25.4</td>
    <td>9739</td>
    <td>123868</td>
    <td>811</td>
    <td>1700</td>
    <td>58.0</td>
    <td>27.5</td>
    <td>39.5</td>
  </tr>
  <tr>
    <td>8.440</td>
    <td>0.8873</td>
    <td>12.7</td>
    <td>19.7</td>
    <td>7558</td>
    <td>96127</td>
    <td>1081</td>
    <td>850</td>
    <td>50.4</td>
    <td>27.0</td>
    <td>47.6</td>
  </tr>
  <tr>
    <td>9.911</td>
    <td>1.0157</td>
    <td>13.0</td>
    <td>23.1</td>
    <td>8875</td>
    <td>112872</td>
    <td>1081</td>
    <td>1275</td>
    <td>53.0</td>
    <td>28.2</td>
    <td>43.8</td>
  </tr>
  <tr>
    <td>12.041</td>
    <td>1.1797</td>
    <td>13.2</td>
    <td>25.9</td>
    <td>9222</td>
    <td>125222</td>
    <td>1081</td>
    <td>1700</td>
    <td>50.5</td>
    <td>29.0</td>
    <td>41.2</td>
  </tr>
  <tr>
    <td>7.372</td>
    <td>0.9456</td>
    <td>10.4</td>
    <td>15.7</td>
    <td>8016</td>
    <td>120988</td>
    <td>540</td>
    <td>631</td>
    <td>67.7</td>
    <td>29.4</td>
    <td>27.9</td>
  </tr>
  <tr>
    <td>8.578</td>
    <td>1.0824</td>
    <td>10.6</td>
    <td>18.1</td>
    <td>9324</td>
    <td>151138</td>
    <td>540</td>
    <td>947</td>
    <td>69.9</td>
    <td>29.9</td>
    <td>25.1</td>
  </tr>
  <tr>
    <td>9.541</td>
    <td>1.1914</td>
    <td>10.7</td>
    <td>20.1</td>
    <td>10371</td>
    <td>168117</td>
    <td>540</td>
    <td>1263</td>
    <td>71.4</td>
    <td>30.2</td>
    <td>23.3</td>
  </tr>
  <tr>
    <td>7.616</td>
    <td>0.8261</td>
    <td>12.0</td>
    <td>16.0</td>
    <td>8278</td>
    <td>134223</td>
    <td>811</td>
    <td>631</td>
    <td>65.1</td>
    <td>32.2</td>
    <td>29.7</td>
  </tr>
  <tr>
    <td>8.867</td>
    <td>0.9456</td>
    <td>12.5</td>
    <td>18.7</td>
    <td>9650</td>
    <td>156299</td>
    <td>811</td>
    <td>947</td>
    <td>65.3</td>
    <td>32.8</td>
    <td>26.9</td>
  </tr>
  <tr>
    <td>9.870</td>
    <td>1.0408</td>
    <td>12.7</td>
    <td>20.8</td>
    <td>10729</td>
    <td>173977</td>
    <td>811</td>
    <td>1263</td>
    <td>66.8</td>
    <td>33.3</td>
    <td>25.0</td>
  </tr>
  <tr>
    <td>7.780</td>
    <td>0.7505</td>
    <td>13.8</td>
    <td>16.4</td>
    <td>8497</td>
    <td>13712</td>
    <td>1081</td>
    <td>631</td>
    <td>59.8</td>
    <td>34.1</td>
    <td>31.0</td>
  </tr>
  <tr>
    <td>9.065</td>
    <td>0.8991</td>
    <td>14.1</td>
    <td>19.1</td>
    <td>9852</td>
    <td>15977</td>
    <td>1081</td>
    <td>947</td>
    <td>62.0</td>
    <td>34.9</td>
    <td>28.1</td>
  </tr>
  <tr>
    <td>10.292</td>
    <td>1.0408</td>
    <td>14.3</td>
    <td>21.2</td>
    <td>10729</td>
    <td>173977</td>
    <td>1081</td>
    <td>1263</td>
    <td>66.8</td>
    <td>35.4</td>
    <td>26.2</td>
  </tr>
  <tr>
    <td>8.770</td>
    <td>1.1179</td>
    <td>10.5</td>
    <td>20.5</td>
    <td>7853</td>
    <td>99850</td>
    <td>540</td>
    <td>850</td>
    <td>68.6</td>
    <td>30.1</td>
    <td>31.6</td>
  </tr>
  <tr>
    <td>10.273</td>
    <td>1.2797</td>
    <td>10.7</td>
    <td>24.0</td>
    <td>9199</td>
    <td>116998</td>
    <td>540</td>
    <td>1275</td>
    <td>71.8</td>
    <td>31.2</td>
    <td>47.0</td>
  </tr>
  <tr>
    <td>11.481</td>
    <td>1.4084</td>
    <td>10.9</td>
    <td>26.8</td>
    <td>10281</td>
    <td>130756</td>
    <td>540</td>
    <td>1700</td>
    <td>74.0</td>
    <td>31.9</td>
    <td>44.0</td>
  </tr>
  <tr>
    <td>9.014</td>
    <td>0.9766</td>
    <td>12.2</td>
    <td>21.0</td>
    <td>8077</td>
    <td>102655</td>
    <td>811</td>
    <td>850</td>
    <td>63.3</td>
    <td>32.4</td>
    <td>34.3</td>
  </tr>
  <tr>
    <td>10.372</td>
    <td>1.1179</td>
    <td>12.6</td>
    <td>24.7</td>
    <td>9426</td>
    <td>120298</td>
    <td>811</td>
    <td>1275</td>
    <td>64.4</td>
    <td>33.8</td>
    <td>49.8</td>
  </tr>
  <tr>
    <td>11.825</td>
    <td>1.2304</td>
    <td>12.8</td>
    <td>27.6</td>
    <td>10589</td>
    <td>134671</td>
    <td>811</td>
    <td>1700</td>
    <td>68.6</td>
    <td>34.7</td>
    <td>46.7</td>
  </tr>
  <tr>
    <td>9.178</td>
    <td>0.8873</td>
    <td>13.8</td>
    <td>21.4</td>
    <td>8218</td>
    <td>104323</td>
    <td>1081</td>
    <td>850</td>
    <td>59.6</td>
    <td>34.1</td>
    <td>56.3</td>
  </tr>
  <tr>
    <td>10.773</td>
    <td>1.0157</td>
    <td>14.2</td>
    <td>25.1</td>
    <td>9647</td>
    <td>122693</td>
    <td>1081</td>
    <td>1275</td>
    <td>62.7</td>
    <td>35.6</td>
    <td>51.7</td>
  </tr>
  <tr>
    <td>12.277</td>
    <td>1.1797</td>
    <td>14.4</td>
    <td>28.1</td>
    <td>10729</td>
    <td>173977</td>
    <td>1081</td>
    <td>1700</td>
    <td>66.8</td>
    <td>36.6</td>
    <td>48.6</td>
  </tr>
  <tr>
    <td>5.014</td>
    <td>0.9456</td>
    <td>11.3</td>
    <td>16.9</td>
    <td>8711</td>
    <td>141424</td>
    <td>540</td>
    <td>631</td>
    <td>80.0</td>
    <td>37.1</td>
    <td>32.9</td>
  </tr>
  <tr>
    <td>9.320</td>
    <td>1.0824</td>
    <td>11.5</td>
    <td>19.6</td>
    <td>10131</td>
    <td>164247</td>
    <td>540</td>
    <td>947</td>
    <td>82.6</td>
    <td>37.8</td>
    <td>29.7</td>
  </tr>
  <tr>
    <td>10.366</td>
    <td>1.1914</td>
    <td>11.6</td>
    <td>21.8</td>
    <td>11268</td>
    <td>182721</td>
    <td>540</td>
    <td>1263</td>
    <td>84.3</td>
    <td>38.1</td>
    <td>27.5</td>
  </tr>
  <tr>
    <td>8.270</td>
    <td>0.8261</td>
    <td>13.4</td>
    <td>17.4</td>
    <td>8991</td>
    <td>145777</td>
    <td>811</td>
    <td>631</td>
    <td>74.4</td>
    <td>40.5</td>
    <td>35.0</td>
  </tr>
  <tr>
    <td>9.628</td>
    <td>0.9456</td>
    <td>13.6</td>
    <td>20.3</td>
    <td>10466</td>
    <td>156707</td>
    <td>811</td>
    <td>947</td>
    <td>77.0</td>
    <td>41.4</td>
    <td>31.7</td>
  </tr>
  <tr>
    <td>10.716</td>
    <td>1.0408</td>
    <td>13.8</td>
    <td>22.6</td>
    <td>11448</td>
    <td>18888</td>
    <td>811</td>
    <td>1263</td>
    <td>78.7</td>
    <td>41.9</td>
    <td>29.4</td>
  </tr>
  <tr>
    <td>8.444</td>
    <td>0.7505</td>
    <td>15.0</td>
    <td>17.8</td>
    <td>9179</td>
    <td>14848</td>
    <td>1081</td>
    <td>631</td>
    <td>70.5</td>
    <td>43.0</td>
    <td>36.5</td>
  </tr>
  <tr>
    <td>9.838</td>
    <td>0.8991</td>
    <td>15.3</td>
    <td>20.7</td>
    <td>10693</td>
    <td>17339</td>
    <td>1081</td>
    <td>947</td>
    <td>73.0</td>
    <td>43.9</td>
    <td>33.1</td>
  </tr>
  <tr>
    <td>10.994</td>
    <td>0.9456</td>
    <td>15.5</td>
    <td>21.7</td>
    <td>11908</td>
    <td>19308</td>
    <td>1081</td>
    <td>1283</td>
    <td>74.7</td>
    <td>44.5</td>
    <td>30.7</td>
  </tr>
</table>

---

## Page 25

Table 7. Summary of Input Parameter Variations Used in Parametric Study

<table>
  <tr>
    <th rowspan="2">Shell Side</th>
    <th colspan="2">Pressure Drops (psi)</th>
    <th rowspan="2">Tube OD (in.)</th>
    <th rowspan="2">Inert Salts</th>
    <th rowspan="2">Temperature Difference (°F)</th>
  </tr>
  <tr>
    <th>Tube Side</th>
    <th></th>
  </tr>
  <tr>
    <td>100, 150, 200</td>
    <td>100, 150, 200</td>
    <td>5/16, 3/8</td>
    <td>NaBF<sub>4</sub>, Flinak</td>
    <td>100</td>
  </tr>
  <tr>
    <td>100, 150, 200</td>
    <td>100, 150, 200</td>
    <td>5/16</td>
    <td>NaBF<sub>4</sub>, Flinak</td>
    <td>125, 150</td>
  </tr>
</table>

The principal results of the parametric calculations are summarized in the series of curves presented in Figs. 4 through 9. Figures 4 through 6 show the effects of pressure drop, tube size, and inert salt on the number of tubes, the tube length, and the heat exchanger fuel inventory for a temperature difference of 100°F between the fuel and inert salt. Figures 7 through 9 show the effects on the same dependent variables of changes in pressure drop and temperature difference between the two fluids for each of the two inert salts, with a tube OD of 5/16 in.

Examination of Fig. 4 reveals that, if one decreases tube OD from 3/8 to 5/16 in., the number of tubes in the bundle increases by approximately 40% for either inert salt, all other things being equal. It can be seen that changes in the tube side, or inert salt, pressure drop are much more effective in reducing the number of tubes in the bundle than the corresponding change in the shell side, or fuel, pressure drop. A change in the salt pressure drop from 100 to 200 psi reduces the number of tubes by approximately 25%, whereas the same change in the fuel pressure drop produces a reduction of only about 5%. For a typical set of conditions, changing the inert salt from NaBF<sub>4</sub> to Flinak produces a reduction in the number of tubes by approximately 10%.

For the same set of changes, Fig. 5 shows the resulting effects on tube length. Reducing the tube OD to 5/16 in. yields, for either inert salt and for a given set of pressure drops, a reduction in the tube length of approximately 20%. As before, an increase in fuel pressure drop produces a reduction in the dependent variable, in this case, about 10% in

---

## Page 26

Fig. 4. Number of Tubes in a Bundle as a Function of Shell and Tube Side Pressure Drops for Two Tube Sizes and Two Inert Salts.

---

## Page 27

Fig. 5. Tube Bundle Length as a Function of Shell and Tube Side Pressure Drops for Two Tube Sizes and Two Inert Salts.

---

## Page 28

Fig. 6. Fuel Salt Volume in Tube Bundle as a Function of Shell and Tube Side Pressure Drops for Two Tube Sizes and Two Inert Salts.

---

## Page 29

Fig. 7. Number of Tubes in a Bundle as a Function of Shell and Tube Side Pressure Drops for Three Temperature Differences and Two Inert Salts.

---

## Page 30

Fig. 8. Tube Bundle Length as a Function of Shell and Tube Size Pressure Drops for Three Temperature Differences and Two Inert Salts.

---

## Page 31

Fig. 9. Fuel Salt Volume in Tube Bundle as a Function of Shell and Tube Side Pressure Drops for Three Temperature Differences and Two Inert Salts.

---

## Page 32

the length. We note, however, that an increase in salt pressure drop has the opposite effect, a doubling of the pressure drop yielding nearly 25% increase in the tube length. With all other conditions fixed, a change of inert salt from NaBF4 to Flinak gives a reduction in tube length of about 10%.

The heat exchanger fuel inventory, a dependent variable of major interest, is shown in Fig. 6. For a given set of conditions, the prescribed reduction in tube OD yields a corresponding reduction in fuel volume of about 25%. Increasing the fuel pressure drop, as before, yields a substantial savings in fuel inventory of nearly 30%. In contrast, however, increasing the salt pressure drop from 100 to 200 psi produces an increase in fuel volume of about 20%. Replacing the inert salt in the secondary circuit with Flinak reduces the heat exchanger fuel inventory by about 20%.

Figures 7 through 9 are intended, primarily, to show the effects of increasing the temperature difference between the two fluid streams. The tube diameter used is the smaller one, 5/16 in. Figure 7 shows that increasing the temperature difference from 100 to 125°F yields a decrease in the number of tubes of approximately 10%. A further increase in the temperature difference to 150°F yields only an additional 5% reduction, giving an overall reduction in the number of tubes of approximately 15% from the 100°F temperature difference reference condition. For the same changes in temperature difference between the two fluids, one observes from Fig. 8 that the corresponding reductions in tube length are 15 and 30%, respectively. Finally, as can be seen from Fig. 9, major savings in fuel inventory can be effected if the temperature difference between the salt streams can be increased. Increasing the difference from 100 to 125°F results in a 25% reduction in fuel inventory and a 150°F difference yields an overall reduction of 40% in the fuel salt volume.

As discussed earlier, a temperature difference of 125°F would probably pose no problems with thermal stresses, but a temperature difference of 150°F might give trouble and would require extensive proof testing because it is difficult to evaluate precisely some of the modes of failure that might prove important.

Table 1 is a concise summary of the information contained in Figs. 4 through 9 as discussed in the preceding paragraphs. This table can be

---

## Page 33

used to make rough estimates of the effects on the number of tubes, the tube length, and the fuel volume of arbitrary combinations of changes in the listed parameters. For example, if we were, simultaneously, to reduce tube OD from 3/8 in. to 5/16 in. and raise the temperature difference from 100°F to 150°F, the relative number of tubes would be approximated by

\[(1.40)(0.85) = 1.19\]

the relative tube length would be

\[(0.80)(0.70) = 0.56\]

and the relative fuel volume would be

\[(0.75)(0.60) = 0.45\]

Actually, some of the effects are interrelated in such a way that taking advantage of one effect may reduce the effect of another, hence it is best to use the charts of Figs. 4 to 9 when estimating the combined effects of several simultaneous changes. If these are not applicable, new calculations can be made using the program appended at the end of this report.

From the equations in the analysis section of this report, it can be shown that the pumping power in either fluid circuit, for a given heat load and fluid temperature change, depends only on the salt properties, the temperature change, and the pressure drop in that circuit. Then, for a given fuel salt and temperature change, the ratio of the total heat exchanger pumping powers for two different inert salts depends only on the ratio of the inert salt pressure drop to the fuel pressure drop. This relation is shown in Fig. 10 for a change in inert salt from NaBF\(_4\) to Flinak, the total pumping power ratio being plotted as a function of the pressure drop ratio. Over the pressure drop ratio range of about 0.5 to 2.0, the corresponding saving in total heat exchanger pumping power is from approximately 10 to about 20%.

---

## Page 34

Fig. 10. Effect of Pressure Drop Ratio on the Reduction of Total Pumping Power with a Change in Inert Salt from NaBF4 to Flinak.

---

## Page 35

CHOICE OF INERT SALT

In recent years sodium fluoroborate has been the favored candidate for use as the inert salt in the intermediate heat transfer fluid system of the MSBR. However, the writers felt that heat transfer considerations make it worthwhile to review the possible advantages and disadvantages of another candidate, Flinak, an inert salt that was employed in many tests carried out under the ANP program.

Materials Compatibility Considerations

The mass transfer and corrosion problems associated with the use of both Flinak and fluoroborate salt were discussed at some length with J. H. DeVan who kindly provided most of the material presented here. The materials compatibility tests cited in this section are best understood if considered in historical perspective. It should be remembered that under the ANP program some difficulties with corrosion and mass transfer were observed in the Inconel loops operated with fluoride salts, particularly those containing UF_4. As a consequence, a series of alloys was tested to develop something having better corrosion resistance than Inconel. Around 40 individual thermal convection loops were built of different nickel-molybdenum alloys containing various additions of titanium, aluminum, chromium, niobium, vanadium, and iron. These loops were tested at 815°C for periods of time ranging from 500 to 1000 hr. All of the loops except those containing large amounts of titanium and aluminum were essentially unaffected by the fuel salt. The development of INOR-8 and Hastelloy-N was an outgrowth of this work, which is reported in Refs. 9 through 16. Unfortunately, no recent tests have been run with Flinak in the latest and most promising alloy, Hastelloy-N, but it is believed that the results of such tests would be more favorable than any of the earlier work because of improved techniques for purifying the salt and loading it in the loop. Note also that Hastelloy-N should be more corrosion resistant than the Hastelloy-B, and elimination of the UF_4 (added to the Flinak in the thermal convection loop tests) should reduce the tendency of the salt to attack the structural material.

---

## Page 36

The results of tests with thermal convection and forced convection loops both with Flinak and with fluoroborate salt are summarized in Table 8. Note that three of the Flinak forced convection loops were operated at over 1700°F with a temperature drop in the salt circuit ranging from 365 to 450°F, a very severe combination of conditions. While the first of these showed some tendency to form subsurface voids as a result of solid state diffusion and selective leaching of iron from the alloy, this effect was not noticable in the other two loops.

The test experience with fluoroborate salt was discussed with J. W. Koger who supplied the information summarized in the lower portion of Table 8. The data fall into two major sets. The first set was carried out with the first fluoroborate salt to become available.17 This material contained about 2000 ppm of oxygen because this was the highest purity obtainable with the usual fluoride purification process; evolution of BF3 prevented a further reduction in impurities. (The vapor pressure of BF3 at 1125°F is 160 mm whereas the vapor pressure of the Flinak is less than 1 mm at the same temperature.) As a consequence of the high concentration of impurities in the first batch of fluoroborate salt, the Croloy 9 Cr-1 Mo loop was attacked very rapidly so that operation had to be terminated after about 1400 hr (Ref. 17). The Hastelloy-N loop, however, was only lightly attacked - at a rate equivalent to about 2 mils/yr - but the cold leg began to plug with Na3CeF6 so that operation was terminated at the end of 10,000 hr (Ref. 17).

The second series of tests was run with a more highly purified fluoroborate salt having a nominal contamination level of 500 ppm of oxygen.18 Three of these loops have been operated for over 20,000 hr with no apparent signs of plug formation or other serious ill effects.19

Melting Point

In the design and operation of any high-temperature liquid system it is always advantageous to reduce the melting point of the fluid employed in order to ease the problems of preheating, filling, and draining the system. Further, if the system is to include a steam generator, it would be highly desirable to be able to make use of a molten salt whose melting

---

## Page 37

<table>
  <tr>
    <th>Molten Salt</th>
    <th>Mode of Circulation</th>
    <th>Structural Material</th>
    <th>Peak Metal Temperature (°F)</th>
    <th>ΔT (°F)</th>
    <th>Test Duration (hr)</th>
    <th>Results</th>
  </tr>
  <tr>
    <td rowspan="3">Flinak (46.5 LiF + 11.5 NaF + 42 KF)</td>
    <td>Thermal convection</td>
    <td>Inconel</td>
    <td>1125</td>
    <td>100</td>
    <td>1000<sup>6</sup></td>
    <td>Attack <1 mil</td>
  </tr>
  <tr>
    <td></td>
    <td>Inconel</td>
    <td>1050</td>
    <td>100</td>
    <td>4360<sup>7</sup></td>
    <td>Attack <2 mils</td>
  </tr>
  <tr>
    <td></td>
    <td>Inconel</td>
    <td>1250</td>
    <td>100</td>
    <td>4373<sup>8</sup></td>
    <td>Attack to 13 mils in the form of subsurface voids along grain boundaries; after-test chemistry indicated that initial salt loading was contaminated with moisture</td>
  </tr>
  <tr>
    <td rowspan="3">Flinak + 2.5% UF<sub>6</sub></td>
    <td>Forced convection</td>
    <td>INOR-8</td>
    <td>1125</td>
    <td>100</td>
    <td>1000<sup>9</sup></td>
    <td>No attack</td>
  </tr>
  <tr>
    <td></td>
    <td>INOR-8</td>
    <td>1250</td>
    <td>100</td>
    <td>1340<sup>9</sup></td>
    <td>No attack</td>
  </tr>
  <tr>
    <td></td>
    <td>INOR-8</td>
    <td>1250</td>
    <td>100</td>
    <td>8760<sup>10</sup></td>
    <td>Attack <1 mil</td>
  </tr>
  <tr>
    <td rowspan="3">Flinak + 2.5% UF<sub>6</sub></td>
    <td>Forced convection</td>
    <td>Inconel</td>
    <td>1200</td>
    <td>100</td>
    <td>8760</td>
    <td>System troubles led to three changes of fluid charge in course of tests; maximum attack was 8 mils in hot zone</td>
  </tr>
  <tr>
    <td></td>
    <td>17 Mo, 6 Fe</td>
    <td>1760</td>
    <td>450</td>
    <td>1000</td>
    <td>Void formation to depth of ~4 mils</td>
  </tr>
  <tr>
    <td></td>
    <td>Ba 1 Ni</td>
    <td>1767</td>
    <td>410</td>
    <td>1000</td>
    <td>Pits present in as-received tubing were slightly accentuated; no noticeable void formation</td>
  </tr>
  <tr>
    <td rowspan="2">92 NaBF<sub>4</sub> + 8 NaF</td>
    <td>Thermal convection</td>
    <td>Hastelloy B</td>
    <td>1710</td>
    <td>365</td>
    <td>1000</td>
    <td>Do above; a few metal crystals noted at pump bowl exit</td>
  </tr>
  <tr>
    <td>Thermal convection</td>
    <td>Croloy 9</td>
    <td>1125</td>
    <td>270</td>
    <td>~1400</td>
    <td>Initial O<sub>2</sub> 2000 ppm; severe attack</td>
  </tr>
  <tr>
    <td rowspan="2">92 NaBF<sub>4</sub> + 8 NaF</td>
    <td>Thermal convection</td>
    <td>Hastelloy N</td>
    <td>1125</td>
    <td>270</td>
    <td>10,000</td>
    <td>Initial O<sub>2</sub> 2000 ppm; attack ~2 mil; loop partially plugged by deposit of Na<sub>3</sub>CrF<sub>6</sub></td>
  </tr>
  <tr>
    <td>Thermal convection</td>
    <td>Cr-1 Mo</td>
    <td>1125</td>
    <td>270</td>
    <td>10,000</td>
    <td>Test continuing</td>
  </tr>
  <tr>
    <td>NaBF<sub>4</sub>-NaF (92-8)</td>
    <td>Thermal convection</td>
    <td>Hastelloy N</td>
    <td>607</td>
    <td>260</td>
    <td>20,380</td>
    <td>Test continuing</td>
  </tr>
  <tr>
    <td>NaBF<sub>4</sub>-NaF (92-8)</td>
    <td>Thermal convection</td>
    <td>Hastelloy N</td>
    <td>607</td>
    <td>300</td>
    <td>28,955</td>
    <td>Test continuing</td>
  </tr>
  <tr>
    <td>LiF-BeF<sub>2</sub>-ThF<sub>4</sub> (73-2-25)</td>
    <td>Thermal convection</td>
    <td>Hastelloy N</td>
    <td>677</td>
    <td>130</td>
    <td>17,880</td>
    <td>Test continuing</td>
  </tr>
  <tr>
    <td>LiF-BeF<sub>2</sub>-UF<sub>4</sub> (65.5-34.0-0.5)</td>
    <td>Thermal convection</td>
    <td>Hastelloy N</td>
    <td>704</td>
    <td>340</td>
    <td>22,240</td>
    <td>Test continuing</td>
  </tr>
  <tr>
    <td>NaBF<sub>4</sub>-NaF (92-8) plus steam additions</td>
    <td>Thermal convection</td>
    <td>Hastelloy N</td>
    <td>607</td>
    <td>212</td>
    <td>14,615</td>
    <td>Test continuing</td>
  </tr>
  <tr>
    <td>LiF-BeF<sub>2</sub>-ThF<sub>4</sub>-UF<sub>4</sub> (68-20-11.7-0.3)</td>
    <td>Thermal convection</td>
    <td>Hastelloy N</td>
    <td>704</td>
    <td>340</td>
    <td>15,930</td>
    <td>Test continuing</td>
  </tr>
  <tr>
    <td>LiF-BeF<sub>2</sub>-ThF<sub>4</sub>-UF<sub>4</sub> (68-20-11.7-0.3) plus bismuth in molybdenum hot finger</td>
    <td>Thermal convection</td>
    <td>Hastelloy N</td>
    <td>704</td>
    <td>340</td>
    <td>4660</td>
    <td>Test continuing</td>
  </tr>
  <tr>
    <td>NaBF<sub>4</sub>-NaF (92-8)</td>
    <td>Thermal convection</td>
    <td>Hastelloy N</td>
    <td>687</td>
    <td>480</td>
    <td>10,515</td>
    <td>Test continuing</td>
  </tr>
</table>

---

## Page 38

point is below the critical temperature for steam, that is, 706°F. One of the outstanding advantages of the fluoroborate salt is that its melting point is 725°F, only about 20°F above the critical temperature for water. Flinak, on the other hand, has a melting point of 876°F, 170°F above the critical temperature. The temperature difference is so large for the latter that thermal stress problems under steam-generator startup conditions would be severe in heat exchangers of conventional design. Fortunately, the reentry tube steam generator proposed in a companion report\(^{20}\) makes use of a steam blanket between the boiling water and the molten salt so that a large temperature difference between the two probably can be accommodated without difficulties with salt freezing, heat transfer instabilities associated with film boiling, or severe thermal stresses. This favorable set of conditions in the steam generator should hold over the whole range of conditions from zero to full power including transients and off-design operating conditions. As a consequence, the difference in melting point is not a controlling consideration in the use of fluoroborate salt rather than Flinak from the steam generator standpoint.

**Leakage Problems**

ORNL experience with high-temperature liquid systems has shown that, while the probability of small leaks between systems can be kept very low, it is not possible to assure that a small leak will never occur in a heat exchanger. Thus it becomes important to choose the fluids in systems coupled by a heat exchanger so that a small leak from either system into the other will not lead to a rapidly progressing failure or to a mess that cannot be cleaned up readily. For example, in the ANP systems it was found that leakage of NaK into systems containing a fuel-bearing salt or vice versa led to the formation of deposits that are highly insoluble in either water or the molten salts, and hence could not be flushed from the system in which they formed. Fortunately, it appears that either the fluoroborate salt or the Flinak would be compatible with either the fuel salt or the steam in this respect. Contamination of the fuel salt by substantial quantities of either boron or natural lithium would pose problems, the \(^6\)Li being much more serious.

---

## Page 39

Off-Gas Problems

In any practical system it is always necessary to have one or more gas lines coupled to the gas space over the liquid in the expansion tank. A variety of troubles has been experienced with material distilling off into these gas lines, particularly in systems in which the vapor pressure of the salt has been appreciable. The limited experience available to date with 92 NaBF4-8 NaF (which has a vapor pressure of 160 mm at 1125°F) indicates that the problems posed by this material as a consequence of the evolution of HFg are manageable, but do require care in the design and operation of the system. The vapor pressure of Flinak is so low that it has never given trouble of this sort.

Heat Transfer Performance

The physical properties of the molten salt used in the intermediate fluid circuit affect not only the size and cost of the intermediate heat exchanger and the boiler, but they also affect the pumping power, the size of the piping, and, as noted above, the fuel inventory. The physical properties of Flinak make it clearly superior to the fluoro-borate salt as a heat transfer and heat transport fluid, the difference running from 20 to 25% in favor of Flinak in all of these items.

Tritium Leakage

Tritium generated in Flinak by delayed neutrons released from the fuel in the intermediate heat exchanger would diffuse into the steam system and thus would introduce hazards problems. The problems are essentially similar to those posed by tritium generation in the fuel salt, but it appears that they can be handled more readily if fluoro-borate is employed rather than Flinak.

---

## Page 40

C
C

---

## Page 41

REFERENCES

1. A. P. Fraas, Conceptual Design of a Molten Salt Reactor with Its Intermediate Heat Exchangers and Fuel Pumps Integrated in a Common Pressure Vessel, internal ORNL memorandum, April 13, 1971.

2. M. M. Yarosh, Evaluation of the Performance of Liquid Metal and Molten Salt Heat Exchangers, Nucl. Sci. and Eng., 8: 32 (1960).

3. E. N. Sieder and G. E. Tate, Heat Transfer and Pressure Drop of Liquids in Tubes, Ind. Eng. Chem., 28: 1429-1435 (1936).

4. A. P. Colburn, A Method of Correlating Forced Convection Heat Transfer Data and a Comparison with Fluid Friction, Trans. AIChE, 29: 174-209 (1933).

5. P. Miller, J. J. Byrnes, and D. M. Benforado, Heat Transfer to Water Flowing Parallel to a Rod Bundle, AIChE Jour., 2: 226-235 (1956).

6. B. Lubarsky and S. J. Kaufman, Review of Experimental Investigations of Liquid-Metal Heat Transfer, NACA TR 1270, 1956.

7. A. P. Fraas and M. N. Ozisik, pp. 60-61, Heat Exchanger Design, John Wiley & Sons, New York, 1965.

8. J. R. McWherter, MSBR Mark I Primary and Secondary Salts and Their Physical Properties, internal memorandum MSR 68-135, Sept. 27, 1968.

9. J. H. DeVan and R. B. Evans, III, Corrosion Behavior of Reactor Materials in Fluoride Salt Mixtures, USAEC Report ORNL-TM-328, Oak Ridge National Laboratory, Sept. 19, 1962.

10. J. H. DeVan and R. S. Crouse, Examination of Nickel-Molybdenum Forced Circulation Loop 7641-9, Oak Ridge National Laboratory, unpublished internal document, Aug. 13, 1957.

11. J. H. DeVan and R. S. Crouse, Examination of Hastelloy B Pump Loops 7641-1B and 7641-2B, Oak Ridge National Laboratory, unpublished internal document, Jan. 17, 1957.

12. MSRP Quarterly Progr. Rept. July 31, 1959, USAEC Report ORNL-2799, Oak Ridge National Laboratory.

13. MSRP Quarterly Progr. Rept. Jan. 31, 1959, USAEC Report ORNL-2684, Oak Ridge National Laboratory.

14. MSRP Quarterly Progr. Rept. Oct. 31, 1958, USAEC Report ORNL-2626, Oak Ridge National Laboratory.

---

## Page 42

15. MSRP Quarterly Progr. Rept. June 30, 1958, USAEC Report ORNL-2551, Oak Ridge National Laboratory.

16. MSRP Quarterly Progr. Rept. Jan. 31, 1958, USAEC Report ORNL-2474, Oak Ridge National Laboratory.

17. J. W. Koger and A. P. Litman, Compatibility of Hastelloy N and Croloy 9M with NaBF4-NaF-KBF4 (90-4-6 mole %) Fluoroborate Salt, USAEC Report ORNL-TM-2490, April 1969.

18. MSRP Semiann. Progr. Rept. Feb. 29, 1968, pp. 218-225, USAEC Report ORNL-4254, Oak Ridge National Laboratory.

19. MSRP Semiann. Progr. Rept. Aug. 31, 1970, pp. 166-176, USAEC Report ORNL-4622, Oak Ridge National Laboratory.

20. A. P. Fraas, A New Approach to the Design of Steam Generators for Molten Salt Reactor Power Plants, USAEC Report ORNL-TM-2953, Oak Ridge National Laboratory (to be published).

---

## Page 43

APPENDICES

---

## Page 44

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

## Page 45

APPENDIX A

Solution of the Heat Exchanger Equations

This appendix gives details of the elimination process involved in going from the equation set, Eqs. 12 through 22, to the single equation in tube-side mass flow, Eq. 23. We begin by using Eqs. 12 and 22 of the text to eliminate the shell-side flow area from the set, giving

\[
G_s^{ND_s} = \frac{C_1}{C_{11}}.
\] (A-1)

We next eliminate the shell-side heat transfer coefficient between Eqs. 14 and 17 and the tube-side heat transfer coefficient between Eqs. 15 and 18 to give

\[
L^{1-S_2ND_s^S2+S_3-1}G_s^{S3\Delta T_s} = \frac{C_3}{C_6},
\] (A-2)

\[
L^{1-T_2ND_t^T3\Delta T_t} = \frac{C_4}{C_7}.
\] (A-3)

By combining Eqs. 16 and 19 with Eqs. A-2 and A-3 the three temperature differences through the two fluid films and the tube wall may be eliminated at one fell swoop to give

\[
L^{-1_N-1}\left[\frac{C_3}{C_6}G_s^{S3}D_s^{1-S_2-S_3}L^{S2} + C_5 + \frac{C_4}{C_7}G_t^{-T_3}L^{T_2}\right] = C_8.
\] (A-4)

We now obtain an expression for the product LN from Eqs. 13 and 21,

\[
L^{-1_N-1} = \frac{G_t^{3-T_5}}{C_2C_{10}},
\] (A-5)

using it in Eq. A-4 to obtain

---

## Page 46

\[
\frac{C_3}{C_2C_6C_{10}} G_t^{3-T_5} G_s^{S_3D_8^1-S_2-S_3L^2S_2} + \frac{C_5}{C_2C_{10}} G_t^{3-T_5}
\]
\[
+ \frac{C_4}{C_2C_7C_{10}} G_t^{3-T_3-T_5L^2T_2} = C_8 \tag{A-6}
\]

The number of tubes, N, may be eliminated between Eqs. 13 and A-1 to give
\[
G_s G_t^{-1} D_s = \frac{C_1}{C_2C_{11}} \tag{A-7}
\]

A rewriting of Eq. 21 yields an expression for the tube length, L,
\[
L = C_{10} G_t^{T_5-2} \tag{A-8}
\]
which may then be used to eliminate tube length from Eqs. 20 and A-6, giving
\[
G_s^{2-S_5G_t^{T_5-2}D_8^1-S_5} = \frac{C_9}{C_{10}} \tag{A-9}
\]
and
\[
\frac{C_3C_{10}^{S_2^2}}{C_2C_6C_{10}} G_t^{3-T_5+S_2(T_5-2)} G_s^{-S_3D_8^1-S_2-S_3} + \frac{C_5}{C_2C_{10}} G_t^{3-T_5}
\]
\[
+ \frac{C_4C_{10}^{T_2}}{C_2C_7C_{10}} G_t^{3-T_3-T_5+T_2(T_5-2)} = C_8 \tag{A-10}
\]

From Eq. A-7, we obtain an expression for the shell side equivalent diameter, D_s,
\[
D_s = \frac{C_1}{C_2C_{11}} G_t G_s^{-1} \tag{A-11}
\]

Then, using this expression in Eqs. A-9 and A-10, we obtain Eqs. A-12 and A-13,

---

## Page 47

\[
G_s^{3-S_5+T_5} = \frac{C_9}{C_{10}} \left[ \frac{C_1}{C_2 C_{11}} \right]^{1+S_5}
\]
(A-12)

\[
\frac{C_3 C_{10}^{S_2}}{C_2 C_6 C_{10} C_{2 C_{11}}} \left[ \frac{C_1}{C_2 C_{11}} \right]^{1-S_2-S_3} G_t^{4-S_3-T_5+S_2(T_5-3)} G_s^{S_2-1} + \frac{C_5}{C_2 C_{10}} G_t^{3-T_5}
\]
\[
+ \frac{C_4 C_{10}^{T_2}}{C_2 C_7 C_{10}} G_t^{3-T_3-T_5+T_2(T_5-2)} = C_8 ,
\]
(A-13)

in which the only remaining unknowns are the two mass flows, \( G_s \) and \( G_t \). Finally, we eliminate the shell-side flow from Eq. A-13 by using

\[
G_s = \left[ \frac{C_9}{C_{10}} \left( \frac{C_1}{C_2 C_{11}} \right)^{1+S_5} \right]^{1/3} G_t^{1+(S_5-T_5)/3} ,
\]
(A-14)

which is simply a rearrangement of Eq. A-12, to give a single equation in which the only unknown is the tube-side mass flow, \( G_t \):

\[
G_t^{3-T_5} +
\frac{C_3 C_{10}^{S_2} C_9}{C_5 C_6 C_{10}} (S_2-1)/3 \left[ \frac{C_1}{C_2 C_{11}} \right]^{1-S_2-S_3+(S_2-1)(1+S_5)/3} G_t^{3-2S_2-S_3+(S_2-1)(2T_5+S_5)/3}
\]
\[
+ \frac{C_4 C_{10}^{T_2}}{C_5 C_7} G_t^{3-T_3-T_5+T_2(T_5-2)} - \frac{C_2 C_8 C_{10}}{C_5} = 0 .
\]
(A-15)

Now, defining coefficients \( C_{19} \), \( C_{20} \), and \( C_{21} \) by

\[
C_{19} = \frac{C_2 C_8 C_{10}}{C_5} ,
\]
(A-16)

\[
C_{20} = \frac{C_3 C_{10}^{S_2} C_9}{C_5 C_6 C_{10}} (S_2-1)/3 \left[ \frac{C_1}{C_2 C_{11}} \right]^{1-S_2-S_3+(S_2-1)(1+S_5)/3} ,
\]
(A-17)

---

## Page 48

\[
C_{21} = \frac{C_4 C_{10}^{T_2}}{C_5 C_7} ,
\]
(A-18)

and exponents \( E_1, E_2, \) and \( E_3 \) by
\[
E_1 = 3 - T_5 ,
\]
(A-19)
\[
E_2 = 3 - 2S_2 - S_3 + (S_2 - 1)(2T_5 + S_5)/3 ,
\]
(A-20)
\[
E_3 = 3 - T_3 - T_5 + T_2(T_5 - 2) ,
\]
(A-21)

we reduce Eq. A-15 to
\[
G_t^{E_1} + C_{20} G_t^{E_2} + C_{21} G_t^{E_3} - C_{19} = 0 ,
\]
(23)

which is Eq. 23 of the text.

---

## Page 49

APPENDIX B: FORTRAN PROGRAM FOR COMPUTER SOLUTION OF THE HEAT EXCHANGER EQUATIONS

A brief description of the operation of a FORTRAN program written for solving the heat exchanger equations presented in this report is given in this Appendix. A computer-prepared printout of the program follows the description. Instructions for program use will be found in Appendix C.

Program Line No.                Operation

1 - 3                           Program identification.
100 - 110                       Declaration statements.
115 - 125                       Compute various constants needed later in the program.
130 - 135                       Advance case number; note that this yields an initial case number equal to one, if not specified. Read and test "NIN"; stop if zero or negative.
140                             Read NIN values into locations J in array DAT.
145 - 185                       Set program variables from array; print case number.
190 - 215                       Convert units; compute quantities needed later.
220 - 335                       Compute coefficients C_1 through C_{21} and exponents E_1 through E_5. Assume turbulent flow, both fluids. Compute estimate for G_t from Eq. 24.
340 - 370                       Newton's Method iteration for G_t; if converged, to line 380.
375                             If iteration fails to converge in 10 trials, print warning message and continue.
380 - 430                       Compute G_S corresponding to G_t; compute actual flow regime and compare with assumed. If in agreement, to line 460; otherwise, to appropriate line, 435-450.
435                             Assume laminar flow on tube side. Repeat 280-430.
440                             Assume laminar flow on shell side. Repeat 280-430.
445                             Assume turbulent flow, tube side. Repeat 280-430.
450 - 455                       Arrival here means that no combination of assumed flows yields a self-consistent result. Program gives up, prints warning message, and reads in the data for the next case. (This has never happened in any of the many calculations made to date.)
460 - 650                       Compute remaining dependent variables, edit, and print.
655                             Return to read in data for next case.

---

## Page 50

660    Program stop.
665 - 700    Subroutines for setting coefficients and exponents according to flow regime.  See Table 3.
705    Input data bank stored after this line.

---

## Page 51

HEATX2

HEATX2. HEAT EXCHANGER DESIGN. M. LAVERNE. 9102 3-5702
19 MAR 1970

REAL MUS, MUT, KS, KT, KWALL, LTUBE, NTUBE
DIMENSION DAT(20)
COMMON CLAM,CURT,S1,S2,S3,S4,S5,T1,T2,T3,T4,T5
PI = 3.141592654; PI04 = PI/4.
CURT = 1./3.; CLAM = 4./10.*CURT
TW0GC = 64.348*3600.*12; CO0 = .5*PI/SQRT(3.)
DAT(20) = DAT(20)*1.0
READ, NIN; IF(NIN) 21,21
READ,CJ,DAT(JJ),I=1,NIN)
0 = DAT(1)
DPS = DAT(2); TSI = DAT(3); TS0 = DAT(4)
CPS = DAT(5); MUS = DAT(6); KS = DAT(7); RH0S = DAT(8)
DPT = DAT(9); TTI = DAT(10); TT0 = DAT(11)
CPT = DAT(12); MUT = DAT(13); KT = DAT(14); RH0T = DAT(15)
DO = DAT(16); TW = DAT(17); KWALL = DAT(18)
RH0W = DAT(19); ICASE = DAT(20)
PRINT 30, ICASE
30FORMAT("CASE ", I3)
DPS = 144.*DPS; DPT = 144.*DPT
DO = DO/12.; TW = TW/12.; DT = DO-2.*TW
AO = PI04*DO*DO; AT = PI04*DT*DT; AW = AO-AT
DTS = TSI-TS0; DTT = TT0-TTI
DT1 = TSI-TT0; DT2 = TS0-TTI
DM = (DO-DT)/LOG(DO/DT)
C08 = DT1; IF(DT1-DT2) 2,3,2
C08 = (DT1-DT2)/LOG(DT1/DT2)
C05 = 0/PI
C01 = Q/(CPS*DTS); C02 = 0/(AT*CPT*DTT)
C03 = COS(DO); C04 = COS(DT); C05 = COS*TW/(DM*KWALL)
C06A = (CPS*KS*2*MUS)*CURT
C07A = (CPT*KT*2*MUT)*CURT/DT
C09A = TW0GC*RH0S*DPS
C10A = TW0GC*RH0T*DPT*DT
C11 = PI04*DO; C12 = C01/(C02*C11); C13 = C03/C05
C14 = C04/C05; C15 = C02*C08/C05; N = 0
CALL STURB; CALL TTURB; IAS = IAT = 1
C06 = C06A*S1/MUS*S3
C07 = C07A*T1*DT/(T2+T3)/MUT*T3
C09 = C09A/(S4*MUS*S5)
C10 = C10A*(DT/MUT)*T5/T4
C16 = C13/C06; C17 = C09/C10; C18 = C14/C07
C19 = C15*C10
E1 = 3.*T5; E4 = (S2-1.)/3.
E2 = 3.*-2.*S2-S3+E4*(2.*T5+S5)
E3 = E1-T3+T2*(T5-2.)
E5 = 1.-S2-S3+E4*(1.+S5)
C20 = C16*C10+S2*C17+E4*C12+E5

---

## Page 52

HEATX2 CONTINUED

335  C21 = C18*C10*T2; GT = 0.9*(C19/(C20+C21))/(1./E2)
340  D0 5 I = 1, 10
345  GT1 = GT+E1; GT2 = GT+E2; GT3 = GT+E3
350  GT20 = C20*GT2; GT21 = C21*GT3
355  FUN = GT1+GT20+GT21-C19
360  DER = (E1*GT1+E2*GT20+E3*GT21)/GT; DGT = FUN/DER
365  GT = GT-DGT; IF(ABS(DGT/GT)-1.E-5) 6
370  5 CONTINUE
375  PRINT, '***NOT CONVERGED. DGT/GT =', DGT/GT
380  6 GS0GT = (C17*C12*(1.+S5)*GT+(SS-T5))*CURT
385  GS = GT*GS0GT; DS = C12/GS0GT
390  RET = GT*DT/MUT; RES = GS*DS/MUS
395  ICT = 0; IF(RET-1502.) 7, ICT = 1
400  7 NT = 0; IF(IAT-ICT) 9,8,9
405  8 NT = 1
410  9 ICS = 0; IF(RES-994.) 10, ICS = 1
415  10NS = 0; IF(IAS-ICS) 12,11,12
420  11NS = 1
425  12IF(NT*NS) 13,13,18
430  13N = N+13 G0 T0 (14,15,16,17) N
435  14CALL TLAM; IAT = 0; G0 T0 4
440  15CALL SLAM; IAS = 0; G0 T0 4
445  16CALL TTURB; IAT = 1; G0 T0 4
450  17PRINT, "ASSUMED AND CALCULATED REGIMES DO NOT AGREE."
455  G0 T0 1
460  18LTUBE = C10*GT*(T5-2.); NTUBE = C02/GT
465  AS = C01/GS; HS = C06*(DS*GS)+S3*(DS/LTUBE)+S2/DS
470  VS = GS/RH0S; VT = GT/RH0T
475  HPS = DPS*AS*VS/1.98E6; HPT = DPT*AT*NTUBE*VT/1.98E6
480  HT = C07*GT*T3/LTUBE*T2; DTW = C05/(LTUBE*NTUBE)
485  FDIT = C14*DTW/HT; FDTS = C13*DTW/HS
490  S = SQRT(C00*DO*(DS*DO))
495  BUNWT = LTUBE*NTUBE*(AT*RH0T+AW*RH0W)+AS*RH0S
500  PRINT 20,0,12.*D0,12.*TW,12.*DT,KWALL,RH0W
505  PRINT 22,DPS/144.,TS1,TS0,CPS,MUS,KS,RH0S,
510  +DPT/144.,TT1,TT0,CPT,MUT,KT,RH0T
515  PRINT 24, NTUBE,LTUBE,12.*S,12.*DS,
520  +AS*LTUBE,AT*LTUBE*NTUBE,AW*LTUBE*NTUBE,BUNWT
525  PRINT 26,C08,DTW,FDTS,HS,FDIT,HT
530  PRINT 28,GT/GS,GS,VS/3600.,HPS,RES,GT,VT/3600.,HPT,RET
535
540  20F0RMAT(/3X"HEAT"3X4(4X"TUBE")7X"TUBE"/
545  +3X"L0AD"7X"0*D"4X"WALL"4X"I*D"6X"K"7X"DENSITY"/
550  +2X"BTU/HR "3(6X"IN")2X"BTU/HR FT F LB/FT*3"/
555  +1PE10-3,0P3F8-4,F9.2,F11.1)
560
565  22F0RMAT(/7X"P DROP T IN T OUT SP. HEAT VISCOS'Y
570  + CONDUCTIV'Y DENSITY"/9X"PSI"5X"F"6X"F"4X"BTU/LB F
575  + LB/HR FT BTU/HR FT F LB/FT*3"/
580  +" FUEL:"F6.0,F8.0,F7.0,F8.3,F10.2,F11.2,F12.1/

---

## Page 53

HEATX2 CONTINUED

585 +" SALT:"F6.0,F8.0,F7.0,F8.3,F10.2,F11.2,F12.1)
590
595 24F0RMAT(//" NUMBER"4X2("TUBE"4X)"EQUIV."6X"VOLUMES"7X"BUNDLE"/
600 +"0F TUBES LENGTH SPACING DIAM'R FUEL SALT TUBE"2X"WEIGHT"/
605 +12X"FT "2(5X"IN"2X)3(2X"FT"3")4X"LB"/F7.0,F8.1,2F9.4,3F6.1,F8.0)
610
615 26F0RMAT(//"4X"LMTD WALL DT"10X" FILM DT COEFFICIENT"/
620 +5X"F"7X"F"16X"F"4X"BTU/HR FT"2 F"/2F8.1,3X" FUEL:",,
625 +F8.1,F11.0/20X"SALT:",F8.1,F11.0)
630
635 28F0RMAT(//"FLOW RATIO"11X"FL0WS"4X"VEL0CITIES PUMPING
640 + REYNOLDS"/3X"GT/GS"11X"LB/HR FT"2 FT/SEC"6X"HP"
645 +5X"NUMBERS"/F8.4,4X" FUEL:"1PE11.4,0PF8.1,F11.0,F10.0/
650 +13X"SALT:"1PE11.4,0PF8.1,F11.0,F10.0//)
655 G0 T0 1
660 21ST0P
665 SUBROUTINE SLAM; COMMON CLAM,CURT,S1,S2,S3,S4,S5,T1,T2,T3,T4,T5
670 S1=CLAM; S2=S3=CURT; S4=64.; S5=1.; RETURN
675 SUBROUTINE TLAM; COMMON CLAM,CURT,S1,S2,S3,S4,S5,T1,T2,T3,T4,T5
680 T1=CLAM; T2=T3=CURT; T4=64.; T5=1.; RETURN
685 SUBROUTINE STURB1COMMON CLAM,CURT,S1,S2,S3,S4,S5,T1,T2,T3,T4,T5
690 S1=.032; S2=0.; S3=.81 S4=.256; S5=.2; RETURN
695 SUBROUTINE TTURB;COMMON CLAM,CURT,S1,S2,S3,S4,S5,T1,T2,T3,T4,T5
700 T1=.023; T2=0.; T3=.8; T4=.184; T5=.2; RETURN
705 $DATA

LENGTH
ABOUT 5800 CHARs.

---

## Page 54

APPENDIX C

SAMPLE COMPUTER PROGRAM INPUT AND OUTPUT

This Appendix contains information on the preparation of input for the computer program described in Appendix B. A suggested input form, completed, and the corresponding paper tape information are shown, followed by a sample printout from a computer run.

Table C-1 shows a suggested input form for HEATX2, with data entered for two sample cases. Note that the given units are not completely consistent but are specified for convenience. Conversion to a consistent set is performed internally by the program.

For each item specified in the column headed "DAT(I)", the corresponding "I" must be given. Also, the pairs of input numbers specified must agree with the corresponding number at the top of the form. Note that for the first case a complete set of input (the first 19 items) must be given. The initial case number need not be specified, in which case the program will start with "one", incrementing by unity for each succeeding case.

For all cases after the first, only those items differing from the immediately preceding case need be changed. Note that if item 20, "Case Number", is specified, the normal sequence of consecutive case numbers is interrupted, continuing with the new value.

A normal termination of the computer run is obtained by specifying "NIN", the pairs of input numbers, to be zero or negative. If "NIN" is omitted, inadvertently or otherwise, an abnormal termination will occur, with an error message that may be disregarded.

Table C-2 is a printout of a paper tape prepared from the specifications of Table C-1. The line numbers shown are not essential; the existing program ends at line 705, so that any greater line number will suffice for starting the tape. It is suggested that an initial line number of roughly 800 or greater be used for input to allow for possible program expansion.

The input is free-form, i.e., the numbers may be typed in any convenient form (note the mixture of exponential, fixed-point, and integer forms) with as many or as few numbers per line as convenient. It may be

---

## Page 55

<table>
  <tr>
    <th colspan="2">Pairs of Input Numbers</th>
    <th colspan="2">19</th>
    <th colspan="2">5</th>
    <th colspan="2">0</th>
  </tr>
  <tr>
    <th>Quantity</th>
    <th>Units</th>
    <th>I</th>
    <th>DAT(I)</th>
    <th>I</th>
    <th>DAT(I)</th>
    <th>I</th>
    <th>DAT(I)</th>
  </tr>
  <tr>
    <td>Heat Load</td>
    <td>Btu/hr</td>
    <td>1</td>
    <td>1.2579</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Shell Side: Pressure Drop</td>
    <td>PsI</td>
    <td>2</td>
    <td>100</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Inlet Temperature</td>
    <td>°F</td>
    <td>3</td>
    <td>1300</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Outlet Temperature</td>
    <td>°F</td>
    <td>4</td>
    <td>1050</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Fluid Specific Heat</td>
    <td>Btu/lb °F</td>
    <td>5</td>
    <td>.324</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>" Viscosity</td>
    <td>lb/hr ft</td>
    <td>6</td>
    <td>23.5</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>" Conductivity</td>
    <td>Btu/hr ft °F</td>
    <td>7</td>
    <td>.58</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>" Density</td>
    <td>lb/ft³</td>
    <td>8</td>
    <td>208</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Tube Side: Pressure Drop</td>
    <td>PsI</td>
    <td>9</td>
    <td>100</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Inlet Temperature</td>
    <td>°F</td>
    <td>10</td>
    <td>950</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Outlet Temperature</td>
    <td>°F</td>
    <td>11</td>
    <td>1200</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Fluid Specific Heat</td>
    <td>Btu/lb °F</td>
    <td>12</td>
    <td>.36</td>
    <td>12</td>
    <td>.437</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>" Viscosity</td>
    <td>lb/hr ft</td>
    <td>13</td>
    <td>1.95</td>
    <td>13</td>
    <td>12.6</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>" Conductivity</td>
    <td>Btu/hr ft °F</td>
    <td>14</td>
    <td>.266</td>
    <td>14</td>
    <td>2.66</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>" Density</td>
    <td>lb/ft³</td>
    <td>15</td>
    <td>119</td>
    <td>15</td>
    <td>132</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Tubes: O. D.</td>
    <td>In</td>
    <td>16</td>
    <td>.3125</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>Wall Thickness</td>
    <td>In</td>
    <td>17</td>
    <td>.023</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>" Conductivity</td>
    <td>Btu/hr ft °F</td>
    <td>18</td>
    <td>11.5</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>" Density</td>
    <td>lb/ft³</td>
    <td>19</td>
    <td>531</td>
    <td></td>
    <td></td>
    <td>20</td>
    <td>19</td>
  </tr>
  <tr>
    <td>Case Number</td>
    <td>- - -</td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
    <td></td>
  </tr>
</table>

Table C-1. Input Form for HEATX2, Showing Sample Input for Two Cases.

---

## Page 56

800  19
801  1.25E9
802  2 100 3 1300 4 1050 5 .324 6 23.5 7 .58 8 208
803  9 100 10 950 11 1200 12 .36 13 1.95 14 .266 15 119
804  16 .3125 17 .023 18 11.5 19 531
805  5
806  12 .437 13 12.6 14 2.66 15 132
807  20 19
808  0

Table C-2. Printout of Paper Tape Prepared from Data of Table C-1.

---

## Page 57

seen by comparing Tables C-1 and C-2 that the particular grouping used puts similar items on one line.

The results of a computer run, using the input tape of Table C-2, are shown in Table C-3. The program spaces the printouts to give two cases per page.

---

## Page 58

CASE 1

HEAT TUBE TUBE TUBE TUBE
LOAD Ø·D. WALL I·D. K DENSITY
BTU/HR IN IN IN BTU/HR FT F LB/FT·3
1.252E+09 .3125 .0230 .2665 11.50 531.0

P DROP T IN T OUT SP· HEAT VISCOS'Y CONDUCTIV'Y DENSITY
PSI F F BTU/LB F LB/HR FT BTU/HR FT F LB/FT·3
FUEL: 100. 1300. 1050. .324 23.50 .58 208.0
SALT: 100. 950. 1200. .360 1.95 .27 119.0

NUMBER TUBE TUBE EQUIV. VOLUMES BUNDLE
OF TUBES LENGTH SPACING DIAM' R FUEL SALT TUBE WEIGHT
FT IN IN FT·3 FT·3 FT·3 LB
4944. 31.5 .4106 .2823 74.9 60.3 22.6 34757.

LMTD WALL DT FILM DT COEFFICIENT
F F F BTU/HR FT·2 F
100.0 17.7 FUEL: 47.0 2091.
SALT: 35.2 3271.

FLOW RATIO
GT/GS FLOWS VELOCITIES PUMPING REYNOLDS
LB/HR FT·2 FT/SEC HP NUMBERS
1.1179 FUEL: 6.4973E+06 8.7 540. 6504.
SALT: 7.2632E+06 17.0 850. 82720.

CASE 19

HEAT TUBE TUBE TUBE TUBE
LOAD Ø·D. WALL I·D. K DENSITY
BTU/HR IN IN IN BTU/HR FT F LB/FT·3
1.252E+09 .3125 .0230 .2665 11.50 531.0

P DROP T IN T OUT SP· HEAT VISCOS'Y CONDUCTIV'Y DENSITY
PSI F F BTU/LB F LB/HR FT BTU/HR FT F LB/FT·3
FUEL: 100. 1300. 1050. .324 23.50 .58 208.0
SALT: 100. 950. 1200. .437 12.60 2.66 132.0

NUMBER TUBE TUBE EQUIV. VOLUMES BUNDLE
OF TUBES LENGTH SPACING DIAM' R FUEL SALT TUBE WEIGHT
FT IN IN FT·3 FT·3 FT·3 LB
4444. 28.1 .4132 .2899 61.7 48.4 18.2 28871.

LMTD WALL DT FILM DT COEFFICIENT
F F F BTU/HR FT·2 F
100.0 22.1 FUEL: 55.2 2218.
SALT: 22.7 6324.

FLOW RATIO
GT/GS FLOWS VELOCITIES PUMPING REYNOLDS
LB/HR FT·2 FT/SEC HP NUMBERS
.9456 FUEL: 7.0404E+06 9.4 540. 7237.
SALT: 6.6575E+06 14.0 631. 11734.

Table C-3. Computer Printout of Results for Input Data of Table C-1.

---

## Page 59

INTERNAL DISTRIBUTION

1. J. L. Anderson
2. H. F. Bauman
3. S. E. Beall
4. M. Bender
5. C. E. Bettis
6. E. S. Bettis
7. E. G. Bohlmann
8. C. J. Borkowski
9. H. I. Bowers
10. R. B. Briggs
11. C. W. Collins
12. J. W. Cooke
13. W. B. Cottrell
14-16. J. L. Crowley
17. F. L. Culler
18. J. R. DiStefano
19. S. J. Ditto
20. W. P. Eatherly
21. J. R. Engel
22. D. E. Ferguson
23-32. A. P. Freas
33. L. D. Fuller
34. W. R. Grimes
35. A. G. Grindell
36. W. O. Harms
37. P. N. Haubenreich
38. R. E. Helms
39. H. W. Hoffman
40. P. R. Kasten
41. J. J. Keyes, Jr.
42. M. E. LaVerne
43. M. I. Lundin
44. R. N. Lyon
45. H. G. MacPherson
46. R. E. MacPherson
47. H. E. McCoy
48. H. C. McCurdy
49. H. A. McLain
50. L. E. McNeese
51. J. R. McWherter
52. A. J. Miller
53. R. L. Moore
54. E. L. Nicholson
55. A. M. Perry
56. R. C. Robertson
57-66. M. W. Rosenthal
67. J. P. Sanders
68. A. W. Savolainen
69-70. Dunlap Scott
71. M. J. Skinner
72. I. Spiewak
73. D. A. Sundberg
74. R. E. Thoma
75. D. B. Trauger
76. A. M. Weinberg
77. J. R. Weir
78. M. E. Whatley
79. G. D. Whitman
80. L. V. Wilson
81-82. Central Research Library
83. Document Reference Section
84-86. Laboratory Records
87. Laboratory Records (LRD-RC)

EXTERNAL DISTRIBUTION

88. David Elias, AEC, Washington
89. R. Jones, AEC, Washington
90. Kermit Laughon, AEC-OSR
91-92. T. W. McIntosh, AEC, Washington
93. M. Shaw, AEC, Washington
94. W. L. Smalley, AEC-ORO
95-96. Division of Technical Information Extension (DTIE)
97. Laboratory and University Division, ORO
98-99. Director, Division of Reactor Licensing, AEC, Washington
100-101. Director, Division of Reactor Standards, AEC, Washington
102-106. Executive Secretary, Advisory Committee on Reactor Safeguards