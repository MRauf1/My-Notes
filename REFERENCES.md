# References

A compact list of fundamental papers referenced in the notes. Within each section (and subsection), entries are in **self-study order**: each work builds on the ones above it, so a section can be read top to bottom as a curriculum (background and textbooks first, then foundational papers, then the works that extend them).

## Machine Learning Foundations
- Hastie, Tibshirani & Friedman (2009). *The Elements of Statistical Learning* (2nd ed.). Springer. — classic statistical-learning text
- Bishop (2006). *Pattern Recognition and Machine Learning*. Springer. — probabilistic ML text
- Goodfellow, Bengio & Courville (2016). *Deep Learning*. MIT Press. — standard deep-learning text

## Expressivity and Depth
- Montúfar, Pascanu, Cho & Bengio (2014). *On the Number of Linear Regions of Deep Neural Networks*. NeurIPS. [arXiv:1402.1869](https://arxiv.org/abs/1402.1869) — [[Linear Regions of ReLU Network]]
- Telgarsky (2016). *Benefits of Depth in Neural Networks*. COLT. [arXiv:1602.04485](https://arxiv.org/abs/1602.04485) — [[Depth Separation]]
- Eldan & Shamir (2016). *The Power of Depth for Feedforward Neural Networks*. COLT. [arXiv:1512.03965](https://arxiv.org/abs/1512.03965) — [[Depth Separation]]
- Lu, Pu, Wang, Hu & Wang (2017). *The Expressive Power of Neural Networks: A View from the Width*. NeurIPS. [arXiv:1709.02540](https://arxiv.org/abs/1709.02540) — [[Universal Approximation Theorem]], [[Width Efficiency]]

## Activation Functions
- Glorot, Bordes & Bengio (2011). *Deep Sparse Rectifier Neural Networks*. AISTATS. [PMLR 15](https://proceedings.mlr.press/v15/glorot11a.html) — [[ReLU Function]], [[Softplus Function]]
- Hendrycks & Gimpel (2016). *Gaussian Error Linear Units (GELUs)*. [arXiv:1606.08415](https://arxiv.org/abs/1606.08415) — [[Gaussian Error Linear Unit]], [[Swish Function]]

## Loss Functions
- Lin, Goyal, Girshick, He & Dollár (2017). *Focal Loss for Dense Object Detection*. ICCV. [arXiv:1708.02002](https://arxiv.org/abs/1708.02002) — [[Focal Loss]]

## Optimization
- Duchi, Hazan & Singer (2011). *Adaptive Subgradient Methods for Online Learning and Stochastic Optimization*. JMLR. [JMLR 12](https://jmlr.org/papers/v12/duchi11a.html) — [[AdaGrad]]
- Kingma & Ba (2015). *Adam: A Method for Stochastic Optimization*. ICLR. [arXiv:1412.6980](https://arxiv.org/abs/1412.6980) — [[Adam]]
- Loshchilov & Hutter (2019). *Decoupled Weight Decay Regularization*. ICLR. [arXiv:1711.05101](https://arxiv.org/abs/1711.05101) — [[AdamW]]
- Goyal et al. (2017). *Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour*. [arXiv:1706.02677](https://arxiv.org/abs/1706.02677) — [[Learning Rate Warm-Up]], [[Batch Size]]
- Nesterov & Spokoiny (2017). *Random Gradient-Free Minimization of Convex Functions*. Foundations of Computational Mathematics 17(2). — [[Gaussian Smoothing Gradient]]
- Suh, Simchowitz, Zhang & Tedrake (2022). *Do Differentiable Simulators Give Better Policy Gradients?* ICML, PMLR 162. [PMLR](https://proceedings.mlr.press/v162/suh22b.html) — [[Bias-Variance Tradeoff for Gradient Descent]]

## Initialization and Normalization
- Glorot & Bengio (2010). *Understanding the Difficulty of Training Deep Feedforward Neural Networks*. AISTATS. [PMLR 9](https://proceedings.mlr.press/v9/glorot10a.html) — [[Xavier Initialization]]
- He, Zhang, Ren & Sun (2015). *Delving Deep into Rectifiers: Surpassing Human-Level Performance on ImageNet Classification*. ICCV. [arXiv:1502.01852](https://arxiv.org/abs/1502.01852) — [[He Initialization]], [[Parametric ReLU]]
- Ioffe & Szegedy (2015). *Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift*. ICML. [arXiv:1502.03167](https://arxiv.org/abs/1502.03167) — [[Batch Normalization]]
- Hoffer, Hubara & Soudry (2017). *Train Longer, Generalize Better: Closing the Generalization Gap in Large Batch Training of Neural Networks*. NeurIPS. [arXiv:1705.08741](https://arxiv.org/abs/1705.08741) — [[Ghost Batch Normalization]]
- Santurkar, Tsipras, Ilyas & Madry (2018). *How Does Batch Normalization Help Optimization?* NeurIPS. [arXiv:1805.11604](https://arxiv.org/abs/1805.11604) — [[Batch Normalization]], [[Internal Covariate Shift]]
- Salimans & Kingma (2016). *Weight Normalization: A Simple Reparameterization to Accelerate Training of Deep Neural Networks*. NeurIPS. [arXiv:1602.07868](https://arxiv.org/abs/1602.07868) — [[Normalization Layer]]
- Ba, Kiros & Hinton (2016). *Layer Normalization*. [arXiv:1607.06450](https://arxiv.org/abs/1607.06450) — [[Layer Normalization]]
- Ulyanov, Vedaldi & Lempitsky (2016). *Instance Normalization: The Missing Ingredient for Fast Stylization*. [arXiv:1607.08022](https://arxiv.org/abs/1607.08022) — [[Instance Normalization]]
- Wu & He (2018). *Group Normalization*. ECCV. [arXiv:1803.08494](https://arxiv.org/abs/1803.08494) — [[Group Normalization]]

## Residual Networks
- He, Zhang, Ren & Sun (2016). *Deep Residual Learning for Image Recognition*. CVPR. [arXiv:1512.03385](https://arxiv.org/abs/1512.03385) — [[Residual Connection]]
- He, Zhang, Ren & Sun (2016). *Identity Mappings in Deep Residual Networks*. ECCV. [arXiv:1603.05027](https://arxiv.org/abs/1603.05027) — [[Residual Connection]]
- Veit, Wilber & Belongie (2016). *Residual Networks Behave Like Ensembles of Relatively Shallow Networks*. NeurIPS. [arXiv:1605.06431](https://arxiv.org/abs/1605.06431) — [[Residual Network as Ensemble]]
- Balduzzi, Frean, Leary, Lewis, Ma & McWilliams (2017). *The Shattered Gradients Problem: If ResNets Are the Answer, Then What Is the Question?* ICML. [arXiv:1702.08591](https://arxiv.org/abs/1702.08591) — [[Shattered Gradients]]

## Transformers
- Sennrich, Haddow & Birch (2016). *Neural Machine Translation of Rare Words with Subword Units*. ACL. [arXiv:1508.07909](https://arxiv.org/abs/1508.07909) — [[Tokenization]]
- Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser & Polosukhin (2017). *Attention Is All You Need*. NeurIPS. [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) — [[Transformer]], [[Self-Attention]], [[Multi-Head Self-Attention]], [[Positional Encoding]], [[Spatial Frequency]]
- Shaw, Uszkoreit & Vaswani (2018). *Self-Attention with Relative Position Representations*. NAACL. [arXiv:1803.02155](https://arxiv.org/abs/1803.02155) — [[Positional Encoding]]
- Xiong et al. (2020). *On Layer Normalization in the Transformer Architecture*. ICML. [arXiv:2002.04745](https://arxiv.org/abs/2002.04745) — [[Transformer Layer]], [[Learning Rate Warm-Up]]
- Devlin, Chang, Lee & Toutanova (2019). *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*. NAACL. [arXiv:1810.04805](https://arxiv.org/abs/1810.04805) — [[Transformer Encoder]]
- Brown et al. (2020). *Language Models are Few-Shot Learners*. NeurIPS. [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) — [[Autoregressive Language Model]], [[Transformer Decoder]]
- Fan, Lewis & Dauphin (2018). *Hierarchical Neural Story Generation*. ACL. [arXiv:1805.04833](https://arxiv.org/abs/1805.04833) — [[Top-K Sampling]]
- Holtzman, Buys, Du, Forbes & Choi (2020). *The Curious Case of Neural Text Degeneration*. ICLR. [arXiv:1904.09751](https://arxiv.org/abs/1904.09751) — [[Nucleus Sampling]], [[Decoding (Language Model)]]
- Child, Gray, Radford & Sutskever (2019). *Generating Long Sequences with Sparse Transformers*. [arXiv:1904.10509](https://arxiv.org/abs/1904.10509) — [[Sparse Attention]]
- Zaheer et al. (2020). *Big Bird: Transformers for Longer Sequences*. NeurIPS. [arXiv:2007.14062](https://arxiv.org/abs/2007.14062) — [[Sparse Attention]]
- Dosovitskiy et al. (2021). *An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale*. ICLR. [arXiv:2010.11929](https://arxiv.org/abs/2010.11929) — [[Vision Transformer]]
- Liu et al. (2021). *Swin Transformer: Hierarchical Vision Transformer using Shifted Windows*. ICCV. [arXiv:2103.14030](https://arxiv.org/abs/2103.14030) — [[Vision Transformer]]
- Radford et al. (2021). *Learning Transferable Visual Models From Natural Language Supervision*. ICML. [arXiv:2103.00020](https://arxiv.org/abs/2103.00020) — [[Contrastive Language-Image Pre-Training]]
- Ramesh et al. (2022). *Hierarchical Text-Conditional Image Generation with CLIP Latents*. [arXiv:2204.06125](https://arxiv.org/abs/2204.06125) — [[Contrastive Language-Image Pre-Training]]

## Graph Neural Networks
- Whitney (1932). *Congruent Graphs and the Connectivity of Graphs*. American Journal of Mathematics 54(1). — [[Line Graph]]
- Bruna, Zaremba, Szlam & LeCun (2014). *Spectral Networks and Locally Connected Networks on Graphs*. ICLR. [arXiv:1312.6203](https://arxiv.org/abs/1312.6203) — [[Spectral Graph Convolution]]
- Defferrard, Bresson & Vandergheynst (2016). *Convolutional Neural Networks on Graphs with Fast Localized Spectral Filtering* (ChebNet). NeurIPS. [arXiv:1606.09375](https://arxiv.org/abs/1606.09375) — [[Spectral Graph Convolution]]
- Kipf & Welling (2017). *Semi-Supervised Classification with Graph Convolutional Networks*. ICLR. [arXiv:1609.02907](https://arxiv.org/abs/1609.02907) — [[Graph Convolutional Network]], [[Neighborhood Aggregation (Graph Neural Network)]], [[Spectral Graph Convolution]]
- Gilmer, Schoenholz, Riley, Vinyals & Dahl (2017). *Neural Message Passing for Quantum Chemistry*. ICML. [arXiv:1704.01212](https://arxiv.org/abs/1704.01212) — [[Graph Neural Network]]
- Hamilton, Ying & Leskovec (2017). *Inductive Representation Learning on Large Graphs* (GraphSAGE). NeurIPS. [arXiv:1706.02216](https://arxiv.org/abs/1706.02216) — [[Neighborhood Sampling]]
- Karypis & Kumar (1998). *A Fast and High Quality Multilevel Scheme for Partitioning Irregular Graphs* (METIS). SIAM Journal on Scientific Computing 20(1). — [[Graph Partitioning]]
- Veličković, Cucurull, Casanova, Romero, Liò & Bengio (2018). *Graph Attention Networks*. ICLR. [arXiv:1710.10903](https://arxiv.org/abs/1710.10903) — [[Graph Attention Network]]
- Xu, Hu, Leskovec & Jegelka (2019). *How Powerful are Graph Neural Networks?* (GIN). ICLR. [arXiv:1810.00826](https://arxiv.org/abs/1810.00826) — [[Graph Convolutional Network]], [[Neighborhood Aggregation (Graph Neural Network)]], [[Graph Neural Network]]
- Li, Han & Wu (2018). *Deeper Insights into Graph Convolutional Networks for Semi-Supervised Learning*. AAAI. [arXiv:1801.07606](https://arxiv.org/abs/1801.07606) — [[Oversmoothing]]
- Alon & Yahav (2021). *On the Bottleneck of Graph Neural Networks and its Practical Implications*. ICLR. [arXiv:2006.05205](https://arxiv.org/abs/2006.05205) — [[Oversquashing]]
- Topping, Di Giovanni, Chamberlain, Dong & Bronstein (2022). *Understanding Over-Squashing and Bottlenecks on Graphs via Curvature*. ICLR. [arXiv:2111.14522](https://arxiv.org/abs/2111.14522) — [[Oversquashing]]

## Generalization and Capacity
- Vapnik & Chervonenkis (1971). *On the Uniform Convergence of Relative Frequencies of Events to Their Probabilities*. Theory of Probability & Its Applications. [doi:10.1137/1116025](https://doi.org/10.1137/1116025) — [[VC Dimension]]
- Belkin, Hsu, Ma & Mandal (2019). *Reconciling Modern Machine-Learning Practice and the Classical Bias-Variance Trade-Off*. PNAS. [arXiv:1812.11118](https://arxiv.org/abs/1812.11118) — [[Double Descent]]
- Nakkiran, Kaplun, Bansal, Yang, Barak & Sutskever (2021). *Deep Double Descent: Where Bigger Models and More Data Hurt*. ICLR 2020 / J. Stat. Mech. [arXiv:1912.02292](https://arxiv.org/abs/1912.02292) — [[Double Descent]]
- Bubeck & Sellke (2021). *A Universal Law of Robustness via Isoperimetry*. NeurIPS. [arXiv:2105.12806](https://arxiv.org/abs/2105.12806) — [[Double Descent]]
- Moreno-Torres, Raeder, Alaiz-Rodríguez, Chawla & Herrera (2012). *A Unifying View on Dataset Shift in Classification*. Pattern Recognition. [doi:10.1016/j.patcog.2011.06.019](https://doi.org/10.1016/j.patcog.2011.06.019) — [[Dataset Shift]]

## Regularization
- Madry, Makelov, Schmidt, Tsipras & Vladu (2018). *Towards Deep Learning Models Resistant to Adversarial Attacks*. ICLR. [arXiv:1706.06083](https://arxiv.org/abs/1706.06083) — [[Adversarial Training]]

## Convolutional Networks
- Lin, Chen & Yan (2014). *Network in Network*. ICLR. [arXiv:1312.4400](https://arxiv.org/abs/1312.4400) — [[1x1 Convolution]]
- Long, Shelhamer & Darrell (2015). *Fully Convolutional Networks for Semantic Segmentation*. CVPR. [arXiv:1411.4038](https://arxiv.org/abs/1411.4038) — [[Transposed Convolution]]
- Tompson, Goroshin, Jain, LeCun & Bregler (2015). *Efficient Object Localization Using Convolutional Networks*. CVPR. [arXiv:1411.4280](https://arxiv.org/abs/1411.4280) — [[Spatial Dropout]]
- Yu & Koltun (2016). *Multi-Scale Context Aggregation by Dilated Convolutions*. ICLR. [arXiv:1511.07122](https://arxiv.org/abs/1511.07122) — [[Dilated Convolution]]
- Odena, Dumoulin & Olah (2016). *Deconvolution and Checkerboard Artifacts*. Distill. [doi:10.23915/distill.00003](https://doi.org/10.23915/distill.00003) — [[Transposed Convolution]]
- DeVries & Taylor (2017). *Improved Regularization of Convolutional Neural Networks with Cutout*. [arXiv:1708.04552](https://arxiv.org/abs/1708.04552) — [[Cutout]]
- Erhan, Bengio, Courville & Vincent (2009). *Visualizing Higher-Layer Features of a Deep Network*. Univ. Montréal Tech. Report 1341. — [[Feature Visualization]]
- Zeiler & Fergus (2014). *Visualizing and Understanding Convolutional Networks*. ECCV. [arXiv:1311.2901](https://arxiv.org/abs/1311.2901) — [[Feature Visualization]]
- Mahendran & Vedaldi (2015). *Understanding Deep Image Representations by Inverting Them*. CVPR. [arXiv:1412.0035](https://arxiv.org/abs/1412.0035) — [[Feature Visualization]]
- Bau, Zhou, Khosla, Oliva & Torralba (2017). *Network Dissection: Quantifying Interpretability of Deep Visual Representations*. CVPR. [arXiv:1704.05796](https://arxiv.org/abs/1704.05796) — [[Network Dissection]]

## Generative Adversarial Networks
- Goodfellow et al. (2014). *Generative Adversarial Nets*. NeurIPS. [arXiv:1406.2661](https://arxiv.org/abs/1406.2661) — [[Generative Adversarial Network]]
- Radford, Metz & Chintala (2016). *Unsupervised Representation Learning with Deep Convolutional Generative Adversarial Networks*. ICLR. [arXiv:1511.06434](https://arxiv.org/abs/1511.06434) — [[DCGAN]]
- Salimans, Goodfellow, Zaremba, Cheung, Radford & Chen (2016). *Improved Techniques for Training GANs*. NeurIPS. [arXiv:1606.03498](https://arxiv.org/abs/1606.03498) — [[Minibatch Discrimination]]
- Arjovsky & Bottou (2017). *Towards Principled Methods for Training Generative Adversarial Networks*. ICLR. [arXiv:1701.04862](https://arxiv.org/abs/1701.04862) — [[Generative Adversarial Network]]
- Arjovsky, Chintala & Bottou (2017). *Wasserstein Generative Adversarial Networks*. ICML. [arXiv:1701.07875](https://arxiv.org/abs/1701.07875) — [[Wasserstein GAN]]
- Gulrajani, Ahmed, Arjovsky, Dumoulin & Courville (2017). *Improved Training of Wasserstein GANs*. NeurIPS. [arXiv:1704.00028](https://arxiv.org/abs/1704.00028) — [[Wasserstein GAN]]
- Miyato, Kataoka, Koyama & Yoshida (2018). *Spectral Normalization for Generative Adversarial Networks*. ICLR. [arXiv:1802.05957](https://arxiv.org/abs/1802.05957) — [[Wasserstein GAN]]
- Mirza & Osindero (2014). *Conditional Generative Adversarial Nets*. [arXiv:1411.1784](https://arxiv.org/abs/1411.1784) — [[Conditional GAN]]
- Odena, Olah & Shlens (2017). *Conditional Image Synthesis with Auxiliary Classifier GANs*. ICML. [arXiv:1610.09585](https://arxiv.org/abs/1610.09585) — [[Auxiliary Classifier GAN]]
- Chen, Duan, Houthooft, Schulman, Sutskever & Abbeel (2016). *InfoGAN: Interpretable Representation Learning by Information Maximizing Generative Adversarial Nets*. NeurIPS. [arXiv:1606.03657](https://arxiv.org/abs/1606.03657) — [[InfoGAN]]
- Isola, Zhu, Zhou & Efros (2017). *Image-to-Image Translation with Conditional Adversarial Networks*. CVPR. [arXiv:1611.07004](https://arxiv.org/abs/1611.07004) — [[Pix2Pix]], [[PatchGAN]]
- Johnson, Alahi & Fei-Fei (2016). *Perceptual Losses for Real-Time Style Transfer and Super-Resolution*. ECCV. [arXiv:1603.08155](https://arxiv.org/abs/1603.08155) — [[Perceptual Loss]]
- Ledig et al. (2017). *Photo-Realistic Single Image Super-Resolution Using a Generative Adversarial Network*. CVPR. [arXiv:1609.04802](https://arxiv.org/abs/1609.04802) — [[SRGAN]]
- Zhu, Park, Isola & Efros (2017). *Unpaired Image-to-Image Translation Using Cycle-Consistent Adversarial Networks*. ICCV. [arXiv:1703.10593](https://arxiv.org/abs/1703.10593) — [[CycleGAN]]
- Huang & Belongie (2017). *Arbitrary Style Transfer in Real-Time with Adaptive Instance Normalization*. ICCV. [arXiv:1703.06868](https://arxiv.org/abs/1703.06868) — [[Adaptive Instance Normalization]]
- Karras, Aila, Laine & Lehtinen (2018). *Progressive Growing of GANs for Improved Quality, Stability, and Variation*. ICLR. [arXiv:1710.10196](https://arxiv.org/abs/1710.10196) — [[Progressive Growing]]
- Brock, Donahue & Simonyan (2019). *Large Scale GAN Training for High Fidelity Natural Image Synthesis* (BigGAN). ICLR. [arXiv:1809.11096](https://arxiv.org/abs/1809.11096) — [[Truncation Trick]]
- Karras, Laine & Aila (2019). *A Style-Based Generator Architecture for Generative Adversarial Networks*. CVPR. [arXiv:1812.04948](https://arxiv.org/abs/1812.04948) — [[StyleGAN]]
- Xia, Zhang, Yang, Xue, Zhou & Yang (2022). *GAN Inversion: A Survey*. TPAMI. [arXiv:2101.05278](https://arxiv.org/abs/2101.05278) — [[GAN Inversion]]

## Normalizing Flows
- Rosenblatt (1952). *Remarks on a Multivariate Transformation*. Annals of Mathematical Statistics 23(3). [doi:10.1214/aoms/1177729394](https://doi.org/10.1214/aoms/1177729394) — [[Knothe-Rosenblatt Rearrangement]], [[Probability Integral Transform]]
- Knothe (1957). *Contributions to the Theory of Convex Bodies*. Michigan Mathematical Journal 4(1). — [[Knothe-Rosenblatt Rearrangement]]
- Bogachev, Kolesnikov & Medvedev (2005). *Triangular Transformations of Measures*. Sbornik: Mathematics 196(3). — [[Knothe-Rosenblatt Rearrangement]], [[Monotone Triangular Map]]
- Carlier, Galichon & Santambrogio (2010). *From Knothe's Transport to Brenier's Map and a Continuation Method for Optimal Transport*. SIAM Journal on Mathematical Analysis 41(6). [arXiv:0810.4153](https://arxiv.org/abs/0810.4153) — [[Knothe-Rosenblatt Rearrangement]]
- Rezende & Mohamed (2015). *Variational Inference with Normalizing Flows*. ICML. [arXiv:1505.05770](https://arxiv.org/abs/1505.05770) — [[Normalizing Flow]]
- Papamakarios, Nalisnick, Rezende, Mohamed & Lakshminarayanan (2021). *Normalizing Flows for Probabilistic Modeling and Inference*. JMLR. [arXiv:1912.02762](https://arxiv.org/abs/1912.02762) — [[Normalizing Flow]]
- Dinh, Krueger & Bengio (2015). *NICE: Non-linear Independent Components Estimation*. ICLR Workshop. [arXiv:1410.8516](https://arxiv.org/abs/1410.8516) — [[Coupling Flow]]
- Dinh, Sohl-Dickstein & Bengio (2017). *Density Estimation Using Real NVP*. ICLR. [arXiv:1605.08803](https://arxiv.org/abs/1605.08803) — [[Coupling Flow]], [[Multi-Scale Flow]]
- Kingma & Dhariwal (2018). *Glow: Generative Flow with Invertible 1x1 Convolutions*. NeurIPS. [arXiv:1807.03039](https://arxiv.org/abs/1807.03039) — [[Glow]], [[Linear Flow]]
- Papamakarios, Pavlakou & Murray (2017). *Masked Autoregressive Flow for Density Estimation*. NeurIPS. [arXiv:1705.07057](https://arxiv.org/abs/1705.07057) — [[Autoregressive Flow]]
- Kingma, Salimans, Jozefowicz, Chen, Sutskever & Welling (2016). *Improved Variational Inference with Inverse Autoregressive Flow*. NeurIPS. [arXiv:1606.04934](https://arxiv.org/abs/1606.04934) — [[Autoregressive Flow]]
- van den Oord et al. (2018). *Parallel WaveNet: Fast High-Fidelity Speech Synthesis*. ICML. [arXiv:1711.10433](https://arxiv.org/abs/1711.10433) — [[Probability Density Distillation]]
- Huang, Krueger, Lacoste & Courville (2018). *Neural Autoregressive Flows*. ICML. [arXiv:1804.00779](https://arxiv.org/abs/1804.00779) — [[Autoregressive Flow]], [[Normalizing Flow Expressivity]]
- Durkan, Bekasov, Murray & Papamakarios (2019). *Neural Spline Flows*. NeurIPS. [arXiv:1906.04032](https://arxiv.org/abs/1906.04032) — [[Elementwise Flow]]
- Hutchinson (1989). *A Stochastic Estimator of the Trace of the Influence Matrix for Laplacian Smoothing Splines*. Communications in Statistics — Simulation and Computation 18(3). — [[Hutchinson's Trace Estimator]]
- Gomez, Ren, Urtasun & Grosse (2017). *The Reversible Residual Network: Backpropagation Without Storing Activations*. NeurIPS. [arXiv:1707.04585](https://arxiv.org/abs/1707.04585) — [[Residual Flow]]
- Behrmann, Grathwohl, Chen, Duvenaud & Jacobsen (2019). *Invertible Residual Networks*. ICML. [arXiv:1811.00995](https://arxiv.org/abs/1811.00995) — [[Residual Flow]]
- Chen, Behrmann, Duvenaud & Jacobsen (2019). *Residual Flows for Invertible Generative Modeling*. NeurIPS. [arXiv:1906.02735](https://arxiv.org/abs/1906.02735) — [[Residual Flow]]
- Chen, Rubanova, Bettencourt & Duvenaud (2018). *Neural Ordinary Differential Equations*. NeurIPS. [arXiv:1806.07366](https://arxiv.org/abs/1806.07366) — [[Continuous Normalizing Flow]]
- Grathwohl, Chen, Bettencourt, Sutskever & Duvenaud (2019). *FFJORD: Free-form Continuous Dynamics for Scalable Reversible Generative Models*. ICLR. [arXiv:1810.01367](https://arxiv.org/abs/1810.01367) — [[Continuous Normalizing Flow]]
- Dupont, Doucet & Teh (2019). *Augmented Neural ODEs*. NeurIPS. [arXiv:1904.01681](https://arxiv.org/abs/1904.01681) — [[Continuous Normalizing Flow]], [[Normalizing Flow Expressivity]]
- Teshima, Ishikawa, Tojo, Oono, Ikeda & Sugiyama (2020). *Coupling-based Invertible Neural Networks Are Universal Diffeomorphism Approximators*. NeurIPS. [arXiv:2006.11469](https://arxiv.org/abs/2006.11469) — [[Normalizing Flow Expressivity]], [[Coupling Flow]]
- Koehler, Mehta & Risteski (2021). *Representational Aspects of Depth and Conditioning in Normalizing Flows*. ICML. [arXiv:2010.01155](https://arxiv.org/abs/2010.01155) — [[Normalizing Flow Expressivity]], [[Coupling Flow]]
- Theis, van den Oord & Bethge (2016). *A Note on the Evaluation of Generative Models*. ICLR. [arXiv:1511.01844](https://arxiv.org/abs/1511.01844) — [[Dequantization]]
- Brehmer & Cranmer (2020). *Flows for Simultaneous Manifold Learning and Density Estimation*. NeurIPS. [arXiv:2003.13913](https://arxiv.org/abs/2003.13913) — [[Normalizing Flow]] (injective/manifold flows)
- Loaiza-Ganem, Ross, Cresswell & Caterini (2022). *Diagnosing and Fixing Manifold Overfitting in Deep Generative Models*. TMLR. [arXiv:2204.07172](https://arxiv.org/abs/2204.07172) — [[Manifold Overfitting]], [[Maximum Likelihood Loss Optimality and Failure Modes]], [[Normalizing Flow]], [[Mutually Singular Measures]]
- Müller, McWilliams, Rousselle, Gross & Novák (2019). *Neural Importance Sampling*. ACM TOG. [arXiv:1808.03856](https://arxiv.org/abs/1808.03856) — [[Elementwise Flow]]
- Liu, Gong & Liu (2023). *Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow*. ICLR. [arXiv:2209.03003](https://arxiv.org/abs/2209.03003) — [[Normalizing Flow]], [[Flow Matching]]
- Albergo & Vanden-Eijnden (2023). *Building Normalizing Flows with Stochastic Interpolants*. ICLR. [arXiv:2209.15571](https://arxiv.org/abs/2209.15571) — [[Flow Matching]]

## Variational Autoencoders
- Blei, Kucukelbir & McAuliffe (2017). *Variational Inference: A Review for Statisticians*. JASA 112(518). [arXiv:1601.00670](https://arxiv.org/abs/1601.00670) — [[Variational Inference]], [[Evidence Lower Bound]]
- Kingma & Welling (2014). *Auto-Encoding Variational Bayes*. ICLR. [arXiv:1312.6114](https://arxiv.org/abs/1312.6114) — [[Variational Autoencoder]], [[Reparameterization Trick]], [[Pathwise Derivative Estimator]]
- Rezende, Mohamed & Wierstra (2014). *Stochastic Backpropagation and Approximate Inference in Deep Generative Models*. ICML. [arXiv:1401.4082](https://arxiv.org/abs/1401.4082) — [[Variational Autoencoder]], [[Reparameterization Trick]]
- Kingma & Welling (2019). *An Introduction to Variational Autoencoders*. Foundations and Trends in Machine Learning 12(4). [arXiv:1906.02691](https://arxiv.org/abs/1906.02691) — [[Variational Autoencoder]], [[Evidence Lower Bound]]
- Burda, Grosse & Salakhutdinov (2016). *Importance Weighted Autoencoders*. ICLR. [arXiv:1509.00519](https://arxiv.org/abs/1509.00519) — [[Variational Autoencoder]]
- Bowman, Vilnis, Vinyals, Dai, Jozefowicz & Bengio (2016). *Generating Sentences from a Continuous Space*. CoNLL. [arXiv:1511.06349](https://arxiv.org/abs/1511.06349) — [[Posterior Collapse]]
- Lucas, Tucker, Grosse & Norouzi (2019). *Don't Blame the ELBO! A Linear VAE Perspective on Posterior Collapse*. NeurIPS. [arXiv:1911.02469](https://arxiv.org/abs/1911.02469) — [[Posterior Collapse]]
- van den Oord, Vinyals & Kavukcuoglu (2017). *Neural Discrete Representation Learning*. NeurIPS. [arXiv:1711.00937](https://arxiv.org/abs/1711.00937) — [[Posterior Collapse]]

## Diffusion Models
- Feller (1949). *On the Theory of Stochastic Processes, with Particular Reference to Applications*. Proc. First Berkeley Symposium on Mathematical Statistics and Probability. — [[Diffusion Model]]
- Anderson (1982). *Reverse-Time Diffusion Equation Models*. Stochastic Processes and their Applications 12(3). — [[Probability Flow ODE]]
- Vincent (2011). *A Connection Between Score Matching and Denoising Autoencoders*. Neural Computation 23(7). — [[Diffusion Model Loss Function]]
- Sohl-Dickstein, Weiss, Maheswaranathan & Ganguli (2015). *Deep Unsupervised Learning using Nonequilibrium Thermodynamics*. ICML. [arXiv:1503.03585](https://arxiv.org/abs/1503.03585) — [[Diffusion Model]]
- Ho, Jain & Abbeel (2020). *Denoising Diffusion Probabilistic Models*. NeurIPS. [arXiv:2006.11239](https://arxiv.org/abs/2006.11239) — [[Diffusion Model]], [[Diffusion Model Loss Function]]
- Song, Sohl-Dickstein, Kingma, Kumar, Ermon & Poole (2021). *Score-Based Generative Modeling through Stochastic Differential Equations*. ICLR. [arXiv:2011.13456](https://arxiv.org/abs/2011.13456) — [[Probability Flow ODE]]
- Song, Meng & Ermon (2021). *Denoising Diffusion Implicit Models*. ICLR. [arXiv:2010.02502](https://arxiv.org/abs/2010.02502) — [[Denoising Diffusion Implicit Model]]
- Nichol & Dhariwal (2021). *Improved Denoising Diffusion Probabilistic Models*. ICML. [arXiv:2102.09672](https://arxiv.org/abs/2102.09672) — [[Diffusion Model]]
- Dhariwal & Nichol (2021). *Diffusion Models Beat GANs on Image Synthesis*. NeurIPS. [arXiv:2105.05233](https://arxiv.org/abs/2105.05233) — [[Classifier Guidance]]
- Ho & Salimans (2022). *Classifier-Free Diffusion Guidance*. NeurIPS Workshop. [arXiv:2207.12598](https://arxiv.org/abs/2207.12598) — [[Classifier-Free Guidance]]
- Ho, Saharia, Chan, Fleet, Norouzi & Salimans (2022). *Cascaded Diffusion Models for High Fidelity Image Generation*. JMLR 23. [arXiv:2106.15282](https://arxiv.org/abs/2106.15282) — [[Cascaded Diffusion Model]]
- Rombach, Blattmann, Lorenz, Esser & Ommer (2022). *High-Resolution Image Synthesis with Latent Diffusion Models*. CVPR. [arXiv:2112.10752](https://arxiv.org/abs/2112.10752) — [[Latent Diffusion Model]]
- Karras, Aittala, Aila & Laine (2022). *Elucidating the Design Space of Diffusion-Based Generative Models*. NeurIPS. [arXiv:2206.00364](https://arxiv.org/abs/2206.00364) — [[Probability Flow ODE]]
- Song, Dhariwal, Chen & Sutskever (2023). *Consistency Models*. ICML. [arXiv:2303.01469](https://arxiv.org/abs/2303.01469) — [[Diffusion Model]]
- Lipman, Chen, Ben-Hamu, Nickel & Le (2023). *Flow Matching for Generative Modeling*. ICLR. [arXiv:2210.02747](https://arxiv.org/abs/2210.02747) — [[Diffusion Model]], [[Normalizing Flow]], [[Flow Matching]]
- Rissanen, Heinonen & Solin (2023). *Generative Modelling with Inverse Heat Dissipation*. ICLR. [arXiv:2206.13397](https://arxiv.org/abs/2206.13397) — [[Diffusion Model]]
- Efron (2011). *Tweedie's Formula and Selection Bias*. JASA 106(496). — [[Tweedie's Formula]]
- Chung, Kim, McCann, Klasky & Ye (2023). *Diffusion Posterior Sampling for General Noisy Inverse Problems*. ICLR. [arXiv:2209.14687](https://arxiv.org/abs/2209.14687) — [[Diffusion Posterior Sampling]]

## Manifold Hypothesis and Intrinsic Dimension
- Sard (1942). *The Measure of the Critical Values of Differentiable Maps*. Bulletin of the AMS 48(12). [doi:10.1090/S0002-9904-1942-07811-6](https://doi.org/10.1090/S0002-9904-1942-07811-6) — [[Manifold Hypothesis]]
- Weyl (1939). *On the Volume of Tubes*. American Journal of Mathematics 61(2). [doi:10.2307/2371513](https://doi.org/10.2307/2371513) — [[Manifold Hypothesis]] (tube formula)
- Federer (1969). *Geometric Measure Theory*. Springer. — [[Manifold Hypothesis]], [[Mutually Singular Measures]] (Lipschitz maps and Hausdorff measure)
- Grassberger & Procaccia (1983). *Measuring the Strangeness of Strange Attractors*. Physica D 9(1–2). [doi:10.1016/0167-2789(83)90298-1](https://doi.org/10.1016/0167-2789(83)90298-1) — [[Intrinsic Dimension]] (correlation dimension)
- Levina & Bickel (2004). *Maximum Likelihood Estimation of Intrinsic Dimension*. NeurIPS. — [[Intrinsic Dimension]]
- Bengio, Courville & Vincent (2013). *Representation Learning: A Review and New Perspectives*. TPAMI 35(8). [arXiv:1206.5538](https://arxiv.org/abs/1206.5538) — [[Manifold Hypothesis]]
- Fefferman, Mitter & Narayanan (2016). *Testing the Manifold Hypothesis*. Journal of the AMS 29(4). [arXiv:1310.0425](https://arxiv.org/abs/1310.0425) — [[Manifold Hypothesis]]
- Pope, Zhu, Abdelkader, Goldblum & Goldstein (2021). *The Intrinsic Dimension of Images and Its Impact on Learning*. ICLR. [arXiv:2104.08894](https://arxiv.org/abs/2104.08894) — [[Intrinsic Dimension]], [[Manifold Hypothesis]]
- Song & Ermon (2019). *Generative Modeling by Estimating Gradients of the Data Distribution*. NeurIPS. [arXiv:1907.05600](https://arxiv.org/abs/1907.05600) — [[Manifold Hypothesis]], [[Diffusion Model]]
- Loaiza-Ganem, Ross, Cresswell & Caterini (2022). *Diagnosing and Fixing Manifold Overfitting in Deep Generative Models*. TMLR. [arXiv:2204.07172](https://arxiv.org/abs/2204.07172) — [[Manifold Overfitting]]

## Hyperparameter Search
- Bergstra & Bengio (2012). *Random Search for Hyper-Parameter Optimization*. JMLR. [JMLR 13](https://jmlr.org/papers/v13/bergstra12a.html) — [[Hyperparameter Search]]
- Snoek, Larochelle & Adams (2012). *Practical Bayesian Optimization of Machine Learning Algorithms*. NeurIPS. [arXiv:1206.2944](https://arxiv.org/abs/1206.2944) — [[Bayesian Optimization]]
- Li, Jamieson, DeSalvo, Rostamizadeh & Talwalkar (2017). *Hyperband: A Novel Bandit-Based Approach to Hyperparameter Optimization*. JMLR. [arXiv:1603.06560](https://arxiv.org/abs/1603.06560) — [[Hyperband]]

## Memory-Efficient Training
- Chen, Xu, Zhang & Guestrin (2016). *Training Deep Nets with Sublinear Memory Cost*. [arXiv:1604.06174](https://arxiv.org/abs/1604.06174) — [[Gradient Checkpointing]]
- Gomez, Ren, Urtasun & Grosse (2017). *The Reversible Residual Network: Backpropagation Without Storing Activations*. NeurIPS. [arXiv:1707.04585](https://arxiv.org/abs/1707.04585) — [[Gradient Checkpointing]]
- Huang et al. (2019). *GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism*. NeurIPS. [arXiv:1811.06965](https://arxiv.org/abs/1811.06965) — [[Micro-Batching]]

## Psychology of Happiness, Control, and Mortality
- Wegner, Schneider, Carter & White (1987). *Paradoxical Effects of Thought Suppression*. Journal of Personality and Social Psychology 53(1). [doi:10.1037/0022-3514.53.1.5](https://doi.org/10.1037/0022-3514.53.1.5) — [[Ironic Process Theory]]
- Wegner (1994). *Ironic Processes of Mental Control*. Psychological Review 101(1). [doi:10.1037/0033-295X.101.1.34](https://doi.org/10.1037/0033-295X.101.1.34) — [[Ironic Process Theory]]
- Mauss, Tamir, Anderson & Savino (2011). *Can Seeking Happiness Make People Unhappy? Paradoxical Effects of Valuing Happiness*. Emotion 11(4). — [[Backwards Law]]
- Wood, Perunovic & Lee (2009). *Positive Self-Statements: Power for Some, Peril for Others*. Psychological Science 20(7). — [[Ironic Process Theory]], [[Self-Talk]]
- Koo, Algoe, Wilson & Gilbert (2008). *It's a Wonderful Life: Mentally Subtracting Positive Events Improves People's Affective States*. Journal of Personality and Social Psychology 95(5). — [[Hedonic Adaptation]]
- David, Cotet, Matu, Mogoase & Stefan (2018). *50 Years of Rational-Emotive and Cognitive-Behavioral Therapy: A Systematic Review and Meta-Analysis*. Journal of Clinical Psychology 74(3). — [[Rational Emotive Behavior Therapy]]
- Ordóñez, Schweitzer, Galinsky & Bazerman (2009). *Goals Gone Wild: The Systematic Side Effects of Overprescribing Goal Setting*. Academy of Management Perspectives 23(1). — [[Goal-Setting Theory]]
- Sarasvathy (2001). *Causation and Effectuation: Toward a Theoretical Shift from Economic Inevitability to Entrepreneurial Contingency*. Academy of Management Review 26(2). — [[Effectuation]]
- Read, Song & Smit (2009). *A Meta-Analytic Review of Effectuation and Venture Performance*. Journal of Business Venturing 24(6). — [[Effectuation]]
- Denrell (2003). *Vicarious Learning, Undersampling of Failure, and the Myths of Management*. Organization Science 14(3). — [[Survivorship Bias]]
- Carleton (2016). *Into the Unknown: A Review and Synthesis of Contemporary Models Involving Uncertainty*. Journal of Anxiety Disorders 39. — [[Intolerance of Uncertainty]]
- Greenberg, Pyszczynski & Solomon (1986). *The Causes and Consequences of a Need for Self-Esteem: A Terror Management Theory*. In *Public Self and Private Self*. Springer. — [[Terror Management Theory]]
- Klein et al. (2022). *Many Labs 4: Failure to Replicate Mortality Salience Effect With and Without Original Author Involvement*. Collabra: Psychology 8(1). — [[Terror Management Theory]]
- Nagel (1970). *Death*. Noûs 4(1). [doi:10.2307/2214297](https://doi.org/10.2307/2214297) — [[Deprivation Account of Death]]
- Hume (1739). *A Treatise of Human Nature*, Book I, Part IV, Section 6. — [[Bundle Theory of Self]]
- Schneier (2003). *Beyond Fear: Thinking Sensibly About Security in an Uncertain World*. Copernicus. — [[Security Theater]]

## Self-Concept, Values, and Emotion Regulation
- Hayes, Wilson, Gifford, Follette & Strosahl (1996). *Experiential Avoidance and Behavioral Disorders: A Functional Dimensional Approach to Diagnosis and Treatment*. Journal of Consulting and Clinical Psychology 64(6). — [[Experiential Avoidance]]
- Ford, Lam, John & Mauss (2018). *The Psychological Health Benefits of Accepting Negative Emotions and Thoughts: Laboratory, Diary, and Longitudinal Evidence*. Journal of Personality and Social Psychology 115(6). — [[Experiential Avoidance]]
- Festinger (1954). *A Theory of Social Comparison Processes*. Human Relations 7(2). — [[Social Comparison Theory]]
- Orben & Przybylski (2019). *The Association Between Adolescent Well-Being and Digital Technology Use*. Nature Human Behaviour 3. — [[Social Comparison Theory]]
- Swann (1983). *Self-Verification: Bringing Social Reality into Harmony with the Self*. In *Psychological Perspectives on the Self*, Vol. 2. — [[Self-Verification Theory]]
- Crocker & Wolfe (2001). *Contingencies of Self-Worth*. Psychological Review 108(3). — [[Contingencies of Self-Worth]]
- Campbell, Bonacci, Shelton, Exline & Bushman (2004). *Psychological Entitlement: Interpersonal Consequences and Validation of a Self-Report Measure*. Journal of Personality Assessment 83(1). — [[Psychological Entitlement]]
- Kasser & Ryan (1996). *Further Examining the American Dream: Differential Correlates of Intrinsic and Extrinsic Goals*. Personality and Social Psychology Bulletin 22(3). — [[Intrinsic and Extrinsic Aspirations]]
- Dittmar, Bond, Hurst & Kasser (2014). *The Relationship Between Materialism and Personal Well-Being: A Meta-Analysis*. Journal of Personality and Social Psychology 107(5). — [[Intrinsic and Extrinsic Aspirations]]
- Killingsworth, Kahneman & Mellers (2023). *Income and Emotional Well-Being: A Conflict Resolved*. PNAS 120(10). — [[Intrinsic and Extrinsic Aspirations]]
- Carstensen, Isaacowitz & Charles (1999). *Taking Time Seriously: A Theory of Socioemotional Selectivity*. American Psychologist 54(3). — [[Socioemotional Selectivity Theory]]
- Ono (1987). *Superstitious Behavior in Humans*. Journal of the Experimental Analysis of Behavior 47(3). — [[Superstitious Behavior]]
- Loftus & Pickrell (1995). *The Formation of False Memories*. Psychiatric Annals 25(12). — [[False Memory]]
- Leary et al. (2017). *Cognitive and Interpersonal Features of Intellectual Humility*. Personality and Social Psychology Bulletin 43(6). — [[Intellectual Humility]]
- Milgram (1963). *Behavioral Study of Obedience*. Journal of Abnormal and Social Psychology 67(4). — [[Milgram Obedience Experiment]]
- Burger (2009). *Replicating Milgram: Would People Still Obey Today?* American Psychologist 64(1). — [[Milgram Obedience Experiment]]
- Scheibehenne, Greifeneder & Todd (2010). *Can There Ever Be Too Many Options? A Meta-Analytic Review of Choice Overload*. Journal of Consumer Research 37(3). — [[Paradox of Choice]]

## Adlerian Psychology
- Kishimi & Koga (2013/2018). *The Courage to Be Disliked*. Atria Books. — [[Adlerian Psychology]] and linked concept notes
- Adler (1927). *Understanding Human Nature*. Greenberg. — [[Adlerian Psychology]], [[Feeling of Inferiority]], [[Lifestyle (Adlerian Psychology)]]
- Adler (1931). *What Life Should Mean to You*. Little, Brown. — [[Contribution to Others]], [[Community Feeling]], [[Life Tasks]]
- Ansbacher & Ansbacher (Eds.) (1956). *The Individual Psychology of Alfred Adler*. Basic Books. — [[Adlerian Psychology]], [[Teleology (Adlerian Psychology)]]
- Felitti et al. (1998). *Relationship of Childhood Abuse and Household Dysfunction to Many of the Leading Causes of Death in Adults: The Adverse Childhood Experiences (ACE) Study*. American Journal of Preventive Medicine 14(4). [doi:10.1016/S0749-3797(98)00017-8](https://doi.org/10.1016/S0749-3797(98)00017-8) — [[Teleology (Adlerian Psychology)]], [[Adverse Childhood Experiences]]
- Bonanno (2004). *Loss, Trauma, and Human Resilience*. American Psychologist 59(1). [doi:10.1037/0003-066X.59.1.20](https://doi.org/10.1037/0003-066X.59.1.20) — [[Teleology (Adlerian Psychology)]]
- Ehlers & Clark (2000). *A Cognitive Model of Posttraumatic Stress Disorder*. Behaviour Research and Therapy 38(4). [doi:10.1016/S0005-7967(99)00123-0](https://doi.org/10.1016/S0005-7967(99)00123-0) — [[Teleology (Adlerian Psychology)]]
- Vukasović & Bratko (2015). *Heritability of Personality: A Meta-Analysis of Behavior Genetic Studies*. Psychological Bulletin 141(4). [doi:10.1037/bul0000017](https://doi.org/10.1037/bul0000017) — [[Lifestyle (Adlerian Psychology)]]
- Roberts, Walton & Viechtbauer (2006). *Patterns of Mean-Level Change in Personality Traits Across the Life Course*. Psychological Bulletin 132(1). — [[Lifestyle (Adlerian Psychology)]]
- Roberts et al. (2017). *A Systematic Review of Personality Trait Change Through Intervention*. Psychological Bulletin 143(2). [doi:10.1037/bul0000088](https://doi.org/10.1037/bul0000088) — [[Lifestyle (Adlerian Psychology)]]
- Baumeister & Leary (1995). *The Need to Belong*. Psychological Bulletin 117(3). [doi:10.1037/0033-2909.117.3.497](https://doi.org/10.1037/0033-2909.117.3.497) — [[Community Feeling]]
- Holt-Lunstad, Smith & Layton (2010). *Social Relationships and Mortality Risk: A Meta-Analytic Review*. PLoS Medicine 7(7). [doi:10.1371/journal.pmed.1000316](https://doi.org/10.1371/journal.pmed.1000316) — [[All Problems Are Interpersonal Relationship Problems]]
- Hawkley & Cacioppo (2010). *Loneliness Matters: A Theoretical and Empirical Review of Consequences and Mechanisms*. Annals of Behavioral Medicine 40(2). — [[All Problems Are Interpersonal Relationship Problems]]
- Berglas & Jones (1978). *Drug Choice as a Self-Handicapping Strategy in Response to Noncontingent Success*. Journal of Personality and Social Psychology 36(4). — [[Inferiority Complex]], [[Self-Handicapping]]
- Kernis (2003). *Toward a Conceptualization of Optimal Self-Esteem*. Psychological Inquiry 14(1). — [[Superiority Complex]]
- Bosson et al. (2008). *Untangling the Links Between Narcissism and Self-Esteem: A Theoretical and Empirical Review*. Social and Personality Psychology Compass 2(3). — [[Superiority Complex]]
- Deci, Koestner & Ryan (1999). *A Meta-Analytic Review of Experiments Examining the Effects of Extrinsic Rewards on Intrinsic Motivation*. Psychological Bulletin 125(6). [doi:10.1037/0033-2909.125.6.627](https://doi.org/10.1037/0033-2909.125.6.627) — [[Vertical and Horizontal Relationships]]
- Henderlong & Lepper (2002). *The Effects of Praise on Children's Intrinsic Motivation: A Review and Synthesis*. Psychological Bulletin 128(5). — [[Vertical and Horizontal Relationships]], [[Process Praise]]
- Soenens & Vansteenkiste (2010). *A Theoretical Upgrade of the Concept of Parental Psychological Control*. Developmental Review 30(1). — [[Separation of Tasks]]
- Dunn, Aknin & Norton (2008). *Spending Money on Others Promotes Happiness*. Science 319(5870). [doi:10.1126/science.1150952](https://doi.org/10.1126/science.1150952) — [[Feeling of Contribution]]
- Steele (1988). *The Psychology of Self-Affirmation: Sustaining the Integrity of the Self*. Advances in Experimental Social Psychology 21. — [[Self-Acceptance]]
- Cohen & Sherman (2014). *The Psychology of Change: Self-Affirmation and Social Psychological Intervention*. Annual Review of Psychology 65. — [[Self-Acceptance]]
- Locke & Latham (2002). *Building a Practically Useful Theory of Goal Setting and Task Motivation*. American Psychologist 57(9). — [[Energeial Life]]
- Gollwitzer & Sheeran (2006). *Implementation Intentions and Goal Achievement: A Meta-Analysis of Effects and Processes*. Advances in Experimental Social Psychology 38. — [[Energeial Life]], [[Implementation Intention]]

- Kishimi & Koga (2016/2019). *The Courage to Be Happy*. Bonnier. — [[Respect (Adlerian Psychology)]], [[Empathy (Adlerian Psychology)]], [[Self-Reliance (Adlerian Psychology)]], [[Adlerian Education]], [[Five Stages of Problem Behavior]], [[Division of Labor (Adlerian Psychology)]], [[Love]]
- Fromm (1956). *The Art of Loving*. Harper & Row. — [[Respect (Adlerian Psychology)]], [[Love]]
- Kant (1784). *An Answer to the Question: What Is Enlightenment?* Berlinische Monatsschrift. — [[Self-Reliance (Adlerian Psychology)]]
- Dreikurs & Soltz (1964). *Children: The Challenge*. Duell, Sloan & Pearce. — [[Five Stages of Problem Behavior]]
- Patterson (1982). *Coercive Family Process*. Castalia. — [[Five Stages of Problem Behavior]]
- Reeve (2009). *Why Teachers Adopt a Controlling Motivating Style Toward Students and How They Can Become More Autonomy Supportive*. Educational Psychologist 44(3). — [[Respect (Adlerian Psychology)]]
- Roseth, Johnson & Johnson (2008). *Promoting Early Adolescents' Achievement and Peer Relationships: The Effects of Cooperative, Competitive, and Individualistic Goal Structures*. Psychological Bulletin 134(2). — [[Adlerian Education]]
- Gershoff & Grogan-Kaylor (2016). *Spanking and Child Outcomes: Old Controversies and New Meta-Analyses*. Journal of Family Psychology 30(4). [doi:10.1037/fam0000191](https://doi.org/10.1037/fam0000191) — [[Adlerian Education]]
- Schiffrin et al. (2014). *Helping or Hovering? The Effects of Helicopter Parenting on College Students' Well-Being*. Journal of Child and Family Studies 23(3). — [[Self-Reliance (Adlerian Psychology)]]
- Davis (1983). *Measuring Individual Differences in Empathy: Evidence for a Multidimensional Approach*. Journal of Personality and Social Psychology 44(1). — [[Empathy (Adlerian Psychology)]]
- Singer & Klimecki (2014). *Empathy and Compassion*. Current Biology 24(18). [doi:10.1016/j.cub.2014.06.054](https://doi.org/10.1016/j.cub.2014.06.054) — [[Empathy (Adlerian Psychology)]]
- Bloom (2016). *Against Empathy: The Case for Rational Compassion*. Ecco. — [[Empathy (Adlerian Psychology)]]
- Bartlett (1932). *Remembering*. Cambridge University Press. — [[Teleology (Adlerian Psychology)]]
- Ross (1989). *Relation of Implicit Theories to the Construction of Personal Histories*. Psychological Review 96(2). — [[Teleology (Adlerian Psychology)]]
- Conway & Pleydell-Pearce (2000). *The Construction of Autobiographical Memories in the Self-Memory System*. Psychological Review 107(2). [doi:10.1037/0033-295X.107.2.261](https://doi.org/10.1037/0033-295X.107.2.261) — [[Teleology (Adlerian Psychology)]]
- Sternberg (1986). *A Triangular Theory of Love*. Psychological Review 93(2). — [[Love]]
- Knee (1998). *Implicit Theories of Relationships: Assessment and Prediction of Romantic Relationship Initiation, Coping, and Longevity*. Journal of Personality and Social Psychology 74(2). — [[Love]]
- Popper (1963). *Conjectures and Refutations*. Routledge. — [[Adlerian Psychology]] (falsifiability critique of Adler)

## Stoic Psychology and Cognitive-Behavioural Therapy
- Hadot (1995). *Philosophy as a Way of Life: Spiritual Exercises from Socrates to Foucault*. Blackwell. — [[Philosophy as a Way of Life]], [[Prosoche]], [[View from Above]], [[Premeditatio Malorum]]
- Hadot (2002). *What Is Ancient Philosophy?* Harvard University Press. — [[Hellenistic Philosophy]], [[Objective Representation (Stoicism)]]
- Hadot (1998). *The Inner Citadel: The Meditations of Marcus Aurelius*. Harvard University Press. — [[Stoicism]] (four features of the Stoic attitude)
- Long (2002). *Epictetus: A Stoic and Socratic Guide to Life*. Oxford University Press. — [[Freedom (Stoicism)]], [[Dichotomy of Control]]
- Sorabji (2000). *Emotion and Peace of Mind: From Stoic Agitation to Christian Temptation*. Oxford University Press. — [[Cognitive Mediation]], [[Propatheia]]
- Foucault (1988). *Technologies of the Self*. University of Massachusetts Press. — [[Premeditatio Malorum]]
- Dubois (1909). *The Psychic Treatment of Nervous Disorders*. Funk & Wagnalls. — [[Persuasion Therapy (Dubois)]]
- Ellis (1962). *Reason and Emotion in Psychotherapy*. Lyle Stuart. — [[Rational Emotive Behavior Therapy]], [[Frustration Tolerance]], [[Autosuggestion]]
- Beck (1976). *Cognitive Therapy and the Emotional Disorders*. International Universities Press. — [[Cognitive Therapy]], [[Cognitive Distortion]], [[Cognitive Triad]]
- Beck, Emery & Greenberg (1985/2005). *Anxiety Disorders and Phobias: A Cognitive Perspective*. Basic Books. — [[Premeditatio Malorum]], [[View from Above]], [[Cognitive Distancing]]
- Dobson & Dozois (2001). *Historical and Philosophical Bases of the Cognitive-Behavioral Therapies*. In *Handbook of Cognitive-Behavioral Therapies*, 2nd ed. Guilford. — [[Cognitive Behavioral Therapy]]
- Robertson (2010). *The Philosophy of Cognitive-Behavioural Therapy (CBT): Stoic Philosophy as Rational and Cognitive Psychotherapy*. Karnac. — [[Cognitive Mediation]], [[Premeditatio Malorum]], [[View from Above]], [[Prosoche]], [[Cognitive Distancing]], [[Objective Representation (Stoicism)]], [[Contemplation of the Sage]], [[Prospective and Retrospective Meditation]], [[Hypomnemata]], [[Philosophical Empathy]], [[Lazy Argument]], [[Frustration Tolerance]], [[Amor Fati]], [[Cognitive Distortion]], [[Persuasion Therapy (Dubois)]], [[Autosuggestion]], [[Hellenistic Philosophy]], [[Cognitive Triad]], [[Socratic Irony]], [[Tetrapharmakos]]
- Lazarus (1991). *Emotion and Adaptation*. Oxford University Press. — [[Cognitive Mediation]]
- Haaga, Dyck & Ernst (1991). *Empirical Status of Cognitive Theory of Depression*. Psychological Bulletin 110(2). — [[Cognitive Triad]]
- Russell (1930). *The Conquest of Happiness*. Allen & Unwin. — [[Premeditatio Malorum]], [[Exposure Therapy]]
- Harrington (2005). *The Frustration Discomfort Scale: Development and Psychometric Properties*. Clinical Psychology & Psychotherapy 12(5). — [[Frustration Tolerance]]
- Korotitsch & Nelson-Gray (1999). *An Overview of Self-Monitoring Research in Assessment and Treatment*. Psychological Assessment 11(4). — [[Hypomnemata]]
- Webb, Miles & Sheeran (2012). *Dealing with Feeling: A Meta-Analysis of the Effectiveness of Strategies Derived from the Process Model of Emotion Regulation*. Psychological Bulletin 138(4). — [[Cognitive Mediation]], [[Cognitive Reappraisal]]
- Kross & Ayduk (2011). *Making Meaning out of Negative Experiences by Self-Distancing*. Current Directions in Psychological Science 20(3). — [[View from Above]]
- Bruehlman-Senecal & Ayduk (2015). *This Too Shall Pass: Temporal Distance and the Regulation of Emotional Distress*. Journal of Personality and Social Psychology 108(2). — [[View from Above]]
- Fresco, Segal, Buis & Kennedy (2007). *Relationship of Posttreatment Decentering and Cognitive Reactivity to Relapse in Major Depression*. Journal of Consulting and Clinical Psychology 75(3). — [[Cognitive Distancing]]
- Kuyken et al. (2016). *Efficacy of Mindfulness-Based Cognitive Therapy in Prevention of Depressive Relapse: An Individual Patient Data Meta-Analysis*. JAMA Psychiatry 73(6). — [[Prosoche]]
- Watkins et al. (2012). *Guided Self-Help Concreteness Training as an Intervention for Major Depression in Primary Care: A Phase II Randomized Controlled Trial*. Psychological Medicine 42(7). — [[Objective Representation (Stoicism)]]
- Shariff et al. (2014). *Free Will and Punishment: A Mechanistic View of Human Nature Reduces Retribution*. Psychological Science 25(8). — [[Philosophical Empathy]]
- Wood, Perunovic & Lee (2009). *Positive Self-Statements: Power for Some, Peril for Others*. Psychological Science 20(7). — [[Autosuggestion]]

## Numerical Linear Algebra
- Horn & Johnson (2013). *Matrix Analysis* (2nd ed.), Ch. 4. Cambridge University Press. — [[Rayleigh Quotient (Linear Algebra)]], [[Courant-Fischer Theorem]] (Thm 4.2.6; Weyl, interlacing)
- Trefethen & Bau (1997). *Numerical Linear Algebra*, Lecture 23. SIAM. — [[Cholesky Decomposition]], [[Multivariate Normal Sampling (Cholesky Factorization)]]
- Golub & Van Loan (2013). *Matrix Computations* (4th ed.). Johns Hopkins University Press. — eigenvalue algorithms, perturbation theory, functions of matrices

## Monte Carlo and Asymptotic Statistics
- Casella & Berger (2002). *Statistical Inference* (2nd ed.), Theorem 2.1.8. Duxbury. — [[Random Variable Transformation]]
- Knight (2000). *Mathematical Statistics*. Chapman & Hall/CRC. — [[Slutsky's Theorem]]
- Johnson, Kotz & Balakrishnan (1994). *Continuous Univariate Distributions*, Vol. 1 (2nd ed.), Ch. 13. Wiley. — [[Truncated Normal Distribution]]
- Azzalini (1985). *A Class of Distributions Which Includes the Normal Ones*. Scandinavian Journal of Statistics 12(2), 171–178. — [[Skew-Normal Distribution]]
- Kagan, Linnik & Rao (1973). *Characterization Problems in Mathematical Statistics*. Wiley. — [[Darmois-Skitovich Theorem]] (normal characterized by independent linear forms)
- McCullagh (1987). *Tensor Methods in Statistics*. Chapman & Hall. [stat.uchicago.edu/~pmcc/tensorbook](https://www.stat.uchicago.edu/~pmcc/tensorbook/) — [[Moment (Statistics)]] (moment and cumulant tensors)
- Hoeffding (1963). *Probability Inequalities for Sums of Bounded Random Variables*. JASA 58(301). — [[Hoeffding's Inequality]]
- Owen (2013). *Monte Carlo Theory, Methods and Examples*. [artowen.su.domains/mc](https://artowen.su.domains/mc/) — [[Simple Monte Carlo]], [[Monte Carlo Confidence Interval]], [[Infinite Moments in Monte Carlo]], [[Pseudorandom Number Generator]], [[Standard Uniform Distribution]], [[Non-Uniform Random Variate Generation]], [[Inverse Transform Sampling]], [[Rejection Sampling]], [[QQ Transformation]], [[Squeeze Function (Rejection Sampling)]], [[Adaptive Rejection Sampling]], [[Gumbel-Max Trick]], [[Array Sampling Method]], [[One-Liner (Random Variate Generation)]], [[Common Random Numbers]], [[Sequential Inversion]], [[Copula]], [[Copula-Marginal Sampling]], [[Multivariate Normal Sampling (Cholesky Factorization)]], [[Multivariate Normal Distribution Conditional Distribution]]
- Sklar (1959). *Fonctions de répartition à n dimensions et leurs marges*. Publications de l'Institut de Statistique de l'Université de Paris 8. — [[Sklar's Theorem]], [[Copula]]
- Nelsen (2006). *An Introduction to Copulas* (2nd ed.). Springer. [doi:10.1007/0-387-28678-0](https://doi.org/10.1007/0-387-28678-0) — [[Copula]], [[Copula-Marginal Sampling]]
- Hall (1992). *The Bootstrap and Edgeworth Expansion*. Springer. — [[Monte Carlo Confidence Interval]] (coverage error $1 - \alpha + O(n^{-1})$)

## Fourier Analysis and Image Processing
- Gonzalez & Woods (2018). *Digital Image Processing* (4th ed.). Pearson. — standard image-processing text
- Torralba, Isola & Freeman (2024). *Foundations of Computer Vision*, Ch. 16: Fourier Analysis. MIT Press. [visionbook.mit.edu](https://visionbook.mit.edu/image_processing_fourier.html) — [[Discrete Fourier Transform]], [[Fourier Transform]], [[Transfer Function (Signal Processing)]]
- Fourier (1822). *Théorie analytique de la chaleur*. Firmin Didot. — [[Fourier Series]], [[Heat Equation]], [[Separation of Variables]]
- Dirichlet (1829). *Sur la convergence des séries trigonométriques qui servent à représenter une fonction arbitraire entre des limites données*. Journal für die reine und angewandte Mathematik 4. — [[Fourier Series Pointwise Convergence Theorem]], [[Dirichlet Kernel]]
- Wilbraham (1848). *On a Certain Periodic Function*. Cambridge and Dublin Mathematical Journal 3. — [[Gibbs Phenomenon]]
- Gibbs (1899). *Fourier's Series*. Nature 59. [doi:10.1038/059606a0](https://doi.org/10.1038/059606a0) — [[Gibbs Phenomenon]]
- Carleson (1966). *On Convergence and Growth of Partial Sums of Fourier Series*. Acta Mathematica 116. [doi:10.1007/BF02392815](https://doi.org/10.1007/BF02392815) — [[Fourier Series L2 Convergence Theorem]]
- Cooley & Tukey (1965). *An Algorithm for the Machine Calculation of Complex Fourier Series*. Mathematics of Computation 19(90). [doi:10.2307/2003354](https://doi.org/10.2307/2003354) — [[Fast Fourier Transform]]
- Oppenheim & Lim (1981). *The Importance of Phase in Signals*. Proceedings of the IEEE 69(5). [doi:10.1109/PROC.1981.12022](https://doi.org/10.1109/PROC.1981.12022) — [[Fourier Amplitude and Phase]]
- Field (1987). *Relations Between the Statistics of Natural Images and the Response Properties of Cortical Cells*. JOSA A 4(12). [doi:10.1364/JOSAA.4.002379](https://doi.org/10.1364/JOSAA.4.002379) — [[Natural Image Amplitude Spectrum]]
- Oliva & Torralba (2001). *Modeling the Shape of the Scene: A Holistic Representation of the Spatial Envelope*. IJCV 42(3). [doi:10.1023/A:1011139631724](https://doi.org/10.1023/A:1011139631724) — [[Fourier Amplitude and Phase]] (amplitude-spectrum scene descriptor)
- Torralba, Isola & Freeman (2024). *Foundations of Computer Vision*, Ch. 17: Blur Filters. MIT Press. [visionbook.mit.edu](https://visionbook.mit.edu/blurring_2.html) — [[Blur Filter]], [[Box Filter]], [[Gaussian Filter]], [[Binomial Filter]], [[DC Gain]], [[Separable Filter]]
- Crow (1984). *Summed-Area Tables for Texture Mapping*. SIGGRAPH. [doi:10.1145/800031.808600](https://doi.org/10.1145/800031.808600) — [[Box Filter]] (integral image)
- Perona & Malik (1990). *Scale-Space and Edge Detection Using Anisotropic Diffusion*. IEEE TPAMI 12(7). [doi:10.1109/34.56205](https://doi.org/10.1109/34.56205) — [[Blur Filter]] (nonlinear, edge-preserving)
- Tomasi & Manduchi (1998). *Bilateral Filtering for Gray and Color Images*. ICCV. [doi:10.1109/ICCV.1998.710815](https://doi.org/10.1109/ICCV.1998.710815) — [[Blur Filter]] (nonlinear, edge-preserving)
- Torralba, Isola & Freeman (2024). *Foundations of Computer Vision*, Ch. 18: Image Derivatives. MIT Press. [visionbook.mit.edu](https://visionbook.mit.edu/derivatives.html) — [[Discrete Image Derivative]], [[Gaussian Derivative]], [[Image Gradient]], [[Laplacian Filter]], [[Retinex Algorithm]]
- Roberts (1963). *Machine Perception of Three-Dimensional Solids*. PhD thesis, MIT. — [[Roberts Cross Operator]]
- Marr & Hildreth (1980). *Theory of Edge Detection*. Proc. R. Soc. Lond. B 207(1167). [doi:10.1098/rspb.1980.0020](https://doi.org/10.1098/rspb.1980.0020) — [[Laplacian Filter]]
- Canny (1986). *A Computational Approach to Edge Detection*. IEEE TPAMI 8(6). — optimal edge detector
- Burt & Adelson (1983). *The Laplacian Pyramid as a Compact Image Code*. IEEE Trans. Communications 31(4). — image pyramids
- Mallat (1989). *A Theory for Multiresolution Signal Decomposition: The Wavelet Representation*. IEEE TPAMI 11(7). — wavelets, multiresolution analysis
- Freeman & Adelson (1991). *The Design and Use of Steerable Filters*. IEEE TPAMI 13(9). [doi:10.1109/34.93808](https://doi.org/10.1109/34.93808) — [[Image Gradient]]
- Lowe (2004). *Distinctive Image Features from Scale-Invariant Keypoints*. IJCV 60(2). [doi:10.1023/B:VISI.0000029664.99615.94](https://doi.org/10.1023/B:VISI.0000029664.99615.94) — [[Image Gradient]] (SIFT)
- Dalal & Triggs (2005). *Histograms of Oriented Gradients for Human Detection*. CVPR. [doi:10.1109/CVPR.2005.177](https://doi.org/10.1109/CVPR.2005.177) — [[Image Gradient]] (HOG)
- Shi & Malik (2000). *Normalized Cuts and Image Segmentation*. IEEE TPAMI 22(8). [doi:10.1109/34.868688](https://doi.org/10.1109/34.868688) — [[Laplacian Filter]], [[Graph Laplacian Matrix]]
- Land & McCann (1971). *Lightness and Retinex Theory*. JOSA 61(1). [doi:10.1364/JOSA.61.000001](https://doi.org/10.1364/JOSA.61.000001) — [[Retinex Algorithm]]
- Barrow & Tenenbaum (1978). *Recovering Intrinsic Scene Characteristics from Images*. In *Computer Vision Systems*, Academic Press. — [[Intrinsic Image Decomposition]]
- Torralba, Isola & Freeman (2024). *Foundations of Computer Vision*, Ch. 19: Temporal Filters. MIT Press. [visionbook.mit.edu](https://visionbook.mit.edu/temporal_filters_v2.html) — [[Brightness Constancy Assumption]], [[Fourier Transform of Moving Image]], [[Spatio-Temporal Filter]], [[Causal Filter]], [[Infinite Impulse Response Filter]], [[Bounded-Input Bounded-Output Stability]], [[Spatio-Temporal Gaussian Filter]]
- Horn & Schunck (1981). *Determining Optical Flow*. Artificial Intelligence 17(1–3). [doi:10.1016/0004-3702(81)90024-2](https://doi.org/10.1016/0004-3702(81)90024-2) — [[Brightness Constancy Assumption]]
- Adelson & Bergen (1985). *Spatiotemporal Energy Models for the Perception of Motion*. JOSA A 2(2). [doi:10.1364/JOSAA.2.000284](https://doi.org/10.1364/JOSAA.2.000284) — [[Fourier Transform of Moving Image]], [[Spatio-Temporal Filter]]

## Computer Graphics
- Marschner & Shirley (2021). *Fundamentals of Computer Graphics* (5th ed.). CRC Press. — [[Rendering]]
- Glassner (1995). *Principles of Digital Image Synthesis*. Morgan Kaufmann. — [[Rendering]] (image formation and physically based rendering)

## Monte Carlo Transport, PDE Solvers and Differentiable Simulation
### Light and Particle Transport
- Metropolis & Ulam (1949). *The Monte Carlo Method*. JASA 44(247). [doi:10.1080/01621459.1949.10483310](https://doi.org/10.1080/01621459.1949.10483310) — [[Monte Carlo Method]]
- Chandrasekhar (1950). *Radiative Transfer*. Oxford University Press. — [[Radiative Transfer Equation]]
- Woodcock, Murphy, Hemmings & Longworth (1965). *Techniques Used in the GEM Code for Monte Carlo Neutronics Calculations in Reactors and Other Systems of Complex Geometry*. ANL-7050, Argonne National Laboratory. — [[Free-Flight Distance Sampling]] (delta tracking)
- Spanier & Gelbard (1969). *Monte Carlo Principles and Neutron Transport Problems*. Addison-Wesley. — origin of most transport variance reduction
- Veach (1997). *Robust Monte Carlo Methods for Light Transport Simulation*. PhD thesis, Stanford. — [[Path Integral (Light Transport)]], [[Multiple Importance Sampling]], [[Bidirectional Path Tracing]]
- Veach & Guibas (1997). *Metropolis Light Transport*. SIGGRAPH. — [[Metropolis Light Transport]]
- Kelemen, Szirmay-Kalos, Antal & Csonka (2002). *A Simple and Robust Mutation Strategy for the Metropolis Light Transport Algorithm*. Computer Graphics Forum 21(3). — [[Metropolis Light Transport]], [[Primary Sample Space]]
- Bitterli et al. (2020). *Spatiotemporal Reservoir Resampling for Real-Time Ray Tracing with Dynamic Direct Lighting*. ACM TOG 39(4). — [[Resampled Importance Sampling]] (ReSTIR)
- Luan, Zhao, Bala & Gkioulekas (2020). *Langevin Monte Carlo Rendering with Gradient-Based Adaptation*. ACM TOG 39(4). [doi:10.1145/3386569.3392382](https://doi.org/10.1145/3386569.3392382) — [[Metropolis Light Transport]], [[Metropolis-Adjusted Langevin Algorithm]]

### Monte Carlo PDE Solvers
- Kakutani (1944). *Two-Dimensional Brownian Motion and Harmonic Functions*. Proc. Imperial Academy 20(10). [doi:10.3792/pia/1195572706](https://doi.org/10.3792/pia/1195572706) — [[Kakutani's Theorem]]
- Kac (1949). *On Distributions of Certain Wiener Functionals*. Trans. AMS 65(1). — [[Kakutani's Theorem]], [[Screened Poisson Equation]] (killing, Feynman–Kac)
- Muller (1956). *Some Continuous Monte Carlo Methods for the Dirichlet Problem*. Annals of Mathematical Statistics 27(3). [doi:10.1214/aoms/1177728169](https://doi.org/10.1214/aoms/1177728169) — [[Walk on Spheres]]
- Sabelfeld & Simonov (1994). *Random Walks on Boundary for Solving PDEs*. VSP. — [[Walk on Boundary]]
- Sawhney & Crane (2020). *Monte Carlo Geometry Processing: A Grid-Free Approach to PDE-Based Methods on Volumetric Domains*. ACM TOG 39(4). — [[Walk on Spheres]]
- Qi, Seyb, Bitterli & Jarosz (2022). *A Bidirectional Formulation for Walk on Spheres*. Computer Graphics Forum 41(4). [doi:10.1111/cgf.14586](https://doi.org/10.1111/cgf.14586) — [[Bidirectional Walk on Spheres]]
- Sawhney, Seyb, Jarosz & Crane (2022). *Grid-Free Monte Carlo for PDEs with Spatially Varying Coefficients*. ACM TOG 41(4). [doi:10.1145/3528223.3530134](https://doi.org/10.1145/3528223.3530134) — [[Delta Tracking]]
- Sawhney, Miller, Gkioulekas & Crane (2023). *Walk on Stars: A Grid-Free Monte Carlo Method for PDEs with Neumann Boundary Conditions*. ACM TOG 42(4). [doi:10.1145/3592398](https://doi.org/10.1145/3592398) — [[Walk on Stars]]
- Miller, Sawhney, Crane & Gkioulekas (2023). *Boundary Value Caching for Walk on Spheres*. ACM TOG 42(4). [doi:10.1145/3592400](https://doi.org/10.1145/3592400) — [[Boundary Value Caching]]
- Miller, Sawhney, Crane & Gkioulekas (2024). *Walkin' Robin: Walk on Stars with Robin Boundary Conditions*. ACM TOG 43(4). [doi:10.1145/3658153](https://doi.org/10.1145/3658153) — [[Robin Walk on Stars]]
- Yılmazer, Vicini & Jakob (2024). *Solving Inverse PDE Problems using Grid-Free Monte Carlo Estimators*. ACM TOG 43(6). [doi:10.1145/3687990](https://doi.org/10.1145/3687990) — [[Differential Walk on Spheres]]
- Yu, Wu, Zhou & Zhao (2024). *A Differential Monte Carlo Solver For the Poisson Equation*. SIGGRAPH Conference Papers. [doi:10.1145/3641519.3657460](https://doi.org/10.1145/3641519.3657460) — [[Differential Walk on Spheres]], [[Normal Derivative Estimation (Walk on Spheres)]]
- Miller, Sawhney, Crane & Gkioulekas (2024). *Differential Walk on Spheres*. ACM TOG 43(6). [doi:10.1145/3687913](https://doi.org/10.1145/3687913) — [[Differential Walk on Spheres]], [[Hadamard's Shape Derivative Formula]]
- Huang, Ling, Zhao & Xu (2025). *Guiding-Based Importance Sampling for Walk on Stars*. SIGGRAPH Conference Papers. [doi:10.1145/3721238.3730593](https://doi.org/10.1145/3721238.3730593) — [[Guided Walk on Stars]]
- Yu, Sawhney, Miller, Wu & Zhao (2025). *Robust Derivative Estimation with Walk on Stars*. ACM TOG 44(6). [doi:10.1145/3763333](https://doi.org/10.1145/3763333) — [[Gradient Walk on Stars]]
- Sawhney, Miller, Gkioulekas & Crane (2025). *State of the Art in Grid-Free Monte Carlo Methods for Partial Differential Equations*. SIGGRAPH Course. [course page](https://rohan-sawhney.github.io/mcgp-resources/) — [[Walk on Spheres]], [[Walk on Stars]] (survey)

### Automatic Differentiation and Adjoints
- Lions (1971). *Optimal Control of Systems Governed by Partial Differential Equations*. Springer, Grundlehren 170. — [[Adjoint State Method]]
- Chavent (1974). *Identification of Functional Parameters in Partial Differential Equations*. Joint Automatic Control Conference, ASME. — [[Adjoint State Method]]
- Ho & Cao (1983). *Perturbation Analysis and Optimization of Queueing Networks*. JOTA 40(4). [doi:10.1007/BF00933971](https://doi.org/10.1007/BF00933971) — [[Pathwise Derivative Estimator]] (infinitesimal perturbation analysis)
- Moses & Churavy (2020). *Instead of Rewriting Foreign Code for Machine Learning, Automatically Synthesize Fast Gradients*. NeurIPS. [paper](https://proceedings.neurips.cc/paper/2020/file/9332c513ef44b682e9347822c2e457ac-Paper.pdf) — [[Automatic Differentiation]] (Enzyme)
- Jakob, Speierer, Roussel & Vicini (2022). *Dr.Jit: A Just-In-Time Compiler for Differentiable Rendering*. ACM TOG 41(4). [arXiv:2202.01284](https://arxiv.org/abs/2202.01284) — [[Automatic Differentiation]]
- Bangaru et al. (2023). *SLANG.D: Fast, Modular and Differentiable Shader Programming*. ACM TOG 42(6). [doi:10.1145/3618353](https://doi.org/10.1145/3618353) — [[Automatic Differentiation]]

### Differentiable Rendering
- Cermelli, Fried & Gurtin (2005). *Transport Relations for Surface Integrals Arising in the Formulation of Balance Laws for Evolving Fluid Interfaces*. J. Fluid Mech. 544. [doi:10.1017/S0022112005006695](https://doi.org/10.1017/S0022112005006695) — [[Surface Transport Theorem]]
- Li, Aittala, Durand & Lehtinen (2018). *Differentiable Monte Carlo Ray Tracing through Edge Sampling*. ACM TOG 37(6). [doi:10.1145/3272127.3275109](https://doi.org/10.1145/3272127.3275109) — [[Edge Sampling (Differentiable Monte Carlo)]]
- Zhang, Wu, Zheng, Gkioulekas, Ramamoorthi & Zhao (2019). *A Differential Theory of Radiative Transfer*. ACM TOG 38(6). [doi:10.1145/3355089.3356522](https://doi.org/10.1145/3355089.3356522) — [[Differentiable Monte Carlo]], [[Radiative Transfer Equation]]
- Loubet, Holzschuch & Jakob (2019). *Reparameterizing Discontinuous Integrands for Differentiable Rendering*. ACM TOG 38(6). [doi:10.1145/3355089.3356510](https://doi.org/10.1145/3355089.3356510) — [[Reparameterization (Differentiable Monte Carlo)]]
- Zhang, Miller, Yan, Gkioulekas & Zhao (2020). *Path-Space Differentiable Rendering*. ACM TOG 39(4). [doi:10.1145/3386569.3392383](https://doi.org/10.1145/3386569.3392383) — [[Differential Path Integral]]
- Bangaru, Li & Durand (2020). *Unbiased Warped-Area Sampling for Differentiable Rendering*. ACM TOG 39(6). [doi:10.1145/3414685.3417833](https://doi.org/10.1145/3414685.3417833) — [[Warped-Area Reparameterization]]
- Nimier-David, Speierer, Ruiz & Jakob (2020). *Radiative Backpropagation: An Adjoint Method for Lightning-Fast Differentiable Rendering*. ACM TOG 39(4). [doi:10.1145/3386569.3392406](https://doi.org/10.1145/3386569.3392406) — [[Path Replay Backpropagation]]
- Vicini, Speierer & Jakob (2021). *Path Replay Backpropagation: Differentiating Light Paths using Constant Memory and Linear Time*. ACM TOG 40(4). [doi:10.1145/3450626.3459804](https://doi.org/10.1145/3450626.3459804) — [[Path Replay Backpropagation]]
- Zhang, Yu & Zhao (2021). *Path-Space Differentiable Rendering of Participating Media*. ACM TOG 40(4). [doi:10.1145/3450626.3459782](https://doi.org/10.1145/3450626.3459782) — [[Differential Path Integral]]
- Zhang, Dong, Doggett & Zhao (2021). *Antithetic Sampling for Monte Carlo Differentiable Rendering*. ACM TOG 40(4). [doi:10.1145/3450626.3459783](https://doi.org/10.1145/3450626.3459783) — [[Antithetic Sampling (Differentiable Rendering)]]
- Bangaru, Michel, Mu, Bernstein, Li & Ragan-Kelley (2021). *Systematically Differentiating Parametric Discontinuities*. ACM TOG 40(4). [doi:10.1145/3450626.3459775](https://doi.org/10.1145/3450626.3459775) — [[Delta Elimination]]
- Wu, Cai, Ramamoorthi & Zhao (2021). *Differentiable Time-Gated Rendering*. ACM TOG 40(6). [doi:10.1145/3478513.3480489](https://doi.org/10.1145/3478513.3480489) — [[Time-Gated Path Integral]], [[Ellipsoidal Connection (Time-Gated Rendering)]]
- Nicolet, Jacobson & Jakob (2021). *Large Steps in Inverse Rendering of Geometry*. ACM TOG 40(6). [doi:10.1145/3478513.3480501](https://doi.org/10.1145/3478513.3480501) — [[Laplacian Preconditioning (Large Steps)]]
- Yan, Lassner, Budge, Dong & Zhao (2022). *Efficient Estimation of Boundary Integrals for Path-Space Differentiable Rendering*. ACM TOG 41(4). [doi:10.1145/3528223.3530080](https://doi.org/10.1145/3528223.3530080) — [[Boundary Integral Guiding]]
- Vicini, Speierer & Jakob (2022). *Differentiable Signed Distance Function Rendering*. ACM TOG 41(4). [doi:10.1145/3528223.3530139](https://doi.org/10.1145/3528223.3530139) — [[Differentiable SDF Rendering]]
- Xu, Bangaru, Li & Zhao (2023). *Warped-Area Reparameterization of Differential Path Integrals*. ACM TOG 42(6). [doi:10.1145/3618330](https://doi.org/10.1145/3618330) — [[Warped-Area Reparameterization]]
- Wang, Wyman, Wu & Zhao (2023). *Amortizing Samples in Physics-Based Inverse Rendering Using ReSTIR*. ACM TOG 42(6). [doi:10.1145/3618331](https://doi.org/10.1145/3618331) — [[Resampled Importance Sampling]]
- Xu, Bangaru, Li & Zhao (2024). *Markov-Chain Monte Carlo Sampling of Visibility Boundaries for Differentiable Rendering*. SIGGRAPH Asia Conference Papers. [doi:10.1145/3680528.3687622](https://doi.org/10.1145/3680528.3687622) — [[Markov Chain Monte Carlo Boundary Sampling]]
- Yan, Pegoraro, Droske, Vorba & Zhao (2024). *Differentiating Variance for Variance-Aware Inverse Rendering*. SIGGRAPH Asia Conference Papers. [doi:10.1145/3680528.3687603](https://doi.org/10.1145/3680528.3687603) — [[Variance-Aware Inverse Rendering]]
- Fischer & Ritschel (2023). *Plateau-Reduced Differentiable Path Tracing*. CVPR. [arXiv:2211.17263](https://arxiv.org/abs/2211.17263) — [[Gaussian Smoothing Gradient]]
- Fischer & Ritschel (2024). *ZeroGrads: Learning Local Surrogates for Non-Differentiable Graphics*. ACM TOG 43(4). [doi:10.1145/3658173](https://doi.org/10.1145/3658173) — [[Learned Local Surrogate Gradient]]
- Wu et al. (2025). *Unbiased Differential Visibility Using Fixed-Step Walk-on-Spherical-Caps And Closest Silhouettes*. ACM TOG 44(4). [doi:10.1145/3731174](https://doi.org/10.1145/3731174) — [[Fixed-Step Walk on Spherical Caps]]
- Xu et al. (2026). *Stochastic Ray Tracing for the Reconstruction of 3D Gaussian Splatting*. CVPR. [arXiv:2603.23637](https://arxiv.org/abs/2603.23637) — [[Stochastic Transparency]]

### Bayesian Inverse Problems
- Guo, Hašan, Yan & Zhao (2020). *A Bayesian Inference Framework for Procedural Material Parameter Estimation*. Computer Graphics Forum 39(7). [doi:10.1111/cgf.14142](https://doi.org/10.1111/cgf.14142) — [[Bayesian Inverse Problem]]
- Zhang, Zhang, Carin & Chen (2020). *Stochastic Particle-Optimization Sampling and the Non-Asymptotic Convergence Theory*. AISTATS, PMLR 108. [PMLR](https://proceedings.mlr.press/v108/zhang20d.html) — [[Stochastic Particle-Optimization Sampling]]
- Zhou, Zhang, Dong, Marshall & Zhao (2024). *Estimating Uncertainty in Appearance Acquisition*. EGSR. [doi:10.2312/sr.20241149](https://doi.org/10.2312/sr.20241149) — [[Stochastic Particle-Optimization Sampling]], [[Bayesian Experimental Design]]

## Computer Vision
- Szeliski (2022). *Computer Vision: Algorithms and Applications* (2nd ed.). Springer. [szeliski.org/Book](https://szeliski.org/Book/) — [[Computer Vision]], [[Computer Vision Problem-Solving Approaches]], [[Three-Part Algorithm Validation]]
- Marr (1982). *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*. Freeman. — [[Marr's Levels of Analysis]]
- Moravec (1988). *Mind Children: The Future of Robot and Human Intelligence*. Harvard University Press. — [[Moravec's Paradox]]
- Poggio, Torre & Koch (1985). *Computational Vision and Regularization Theory*. Nature 317(6035). — [[Inverse Problem]] (vision as regularized ill-posed problems)
- Geman & Geman (1984). *Stochastic Relaxation, Gibbs Distributions, and the Bayesian Restoration of Images*. IEEE TPAMI 6(6). — [[Inverse Problem]] (MRF/MAP formulation, Gibbs sampler)
- Hartley & Zisserman (2004). *Multiple View Geometry in Computer Vision* (2nd ed.). Cambridge University Press. — [[Computer Vision]] (standard geometric-vision text)
- Forsyth & Ponce (2011). *Computer Vision: A Modern Approach* (2nd ed.). Pearson. — standard vision text
- Palmer (1999). *Vision Science: Photons to Phenomenology*. MIT Press. — [[Vision]] (human perception text)
- Goodale & Milner (1992). *Separate Visual Pathways for Perception and Action*. Trends in Neurosciences 15(1). — [[Vision Eye Pathway]]
- Fischler & Elschlager (1973). *The Representation and Matching of Pictorial Structures*. IEEE Trans. Computers C-22(1). — pictorial structures (parts-based models)
- Turk & Pentland (1991). *Eigenfaces for Recognition*. Journal of Cognitive Neuroscience 3(1). — [[Principal Component Analysis]] (eigenfaces)
- Triggs, McLauchlan, Hartley & Fitzgibbon (2000). *Bundle Adjustment — A Modern Synthesis*. In *Vision Algorithms: Theory and Practice*, LNCS 1883. Springer. — bundle adjustment
- Boykov, Veksler & Zabih (2001). *Fast Approximate Energy Minimization via Graph Cuts*. IEEE TPAMI 23(11). — graph-cut MRF optimization
- Debevec & Malik (1997). *Recovering High Dynamic Range Radiance Maps from Photographs*. SIGGRAPH. — HDR, computational photography
- Barron & Malik (2015). *Shape, Illumination, and Reflectance from Shading*. IEEE TPAMI 37(8). — [[Intrinsic Image Decomposition]] (inverse rendering with priors)
- Lowe. *The Computer Vision Industry* (list of commercial vision applications; possibly unmaintained). [cs.ubc.ca/~lowe/vision.html](https://www.cs.ubc.ca/~lowe/vision.html) — [[Computer Vision]]
- Kerbl, Kopanas, Leimkühler & Drettakis (2023). *3D Gaussian Splatting for Real-Time Radiance Field Rendering*. ACM TOG 42(4). [doi:10.1145/3592433](https://doi.org/10.1145/3592433) — [[3D Gaussian Splatting]]

## Spectral Theory of Differential Operators
- Courant & Hilbert (1953). *Methods of Mathematical Physics*, Vol. I. Interscience. — [[Eigenfunction]], [[Dirichlet Energy]], [[Robin Eigenvalue Problem on an Interval]] (min–max principle, eigenvalue bracketing)
- Weyl (1911). *Über die asymptotische Verteilung der Eigenwerte*. Nachrichten der Königlichen Gesellschaft der Wissenschaften zu Göttingen. — [[Eigenfunction]] (Weyl's law)
- Kac (1966). *Can One Hear the Shape of a Drum?* American Mathematical Monthly 73(4). [doi:10.2307/2313748](https://doi.org/10.2307/2313748) — [[Wave Equation on a Finite Interval]], [[Laplacian Filter]]
- Gordon, Webb & Wolpert (1992). *One Cannot Hear the Shape of a Drum*. Bulletin of the AMS 27(1):134–138. [doi:10.1090/S0273-0979-1992-00289-6](https://doi.org/10.1090/S0273-0979-1992-00289-6) — [[Characteristic Function (Probability)]]
- Heyde (1963). *On a Property of the Lognormal Distribution*. JRSS B 25(2):392–393. [doi:10.1111/j.2517-6161.1963.tb00521.x](https://doi.org/10.1111/j.2517-6161.1963.tb00521.x) — [[Moment Problem]]

## Discrete Differential Geometry
- Riemann (1854, publ. 1868). *Über die Hypothesen, welche der Geometrie zu Grunde liegen*. Abhandlungen der Königlichen Gesellschaft der Wissenschaften zu Göttingen 13. — [[Riemannian Metric]]
- Fréchet (1906). *Sur quelques points du calcul fonctionnel*. Rendiconti del Circolo Matematico di Palermo 22. — [[Metric]], [[Riemannian Metric]] (origin of metric spaces)
- Hatcher (2002). *Algebraic Topology*. Cambridge University Press, Ch. 0 (CW complexes). [pi.math.cornell.edu/~hatcher/AT/ATpage.html](https://pi.math.cornell.edu/~hatcher/AT/ATpage.html) — [[Halfedge Mesh]]
- Crane (2018). *Discrete Differential Geometry: An Applied Introduction*. Course notes, Carnegie Mellon University. [cs.cmu.edu/~kmcrane/Projects/DDG](https://www.cs.cmu.edu/~kmcrane/Projects/DDG/) — [[Combinatorial Surface]], [[Abstract Simplicial Complex]], [[Simplicial Surface]], [[Halfedge Mesh]], [[Euler Characteristic]], [[Smooth Surface]], [[Induced Metric]], [[Gauss Map]], [[Shape Operator]], [[Principal Curvature]], [[Mean Curvature]], [[Gaussian Curvature]], [[Second Fundamental Form]], [[Bilinear Form]]

## Set Theory and Measure Theory Foundations
- Stanford Encyclopedia of Philosophy, *Set Theory* and its supplement *Zermelo-Fraenkel Set Theory (ZF)*. [plato.stanford.edu/entries/set-theory](https://plato.stanford.edu/entries/set-theory/) — [[Axiom of Infinity]]
- Folland (1999). *Real Analysis: Modern Techniques and Their Applications*, 2nd ed. Wiley. — [[Limit Superior and Limit Inferior of Sets]], [[Axiom of Choice]], [[Zorn's Lemma]], [[Well-Ordered Set]], [[Set of Countable Ordinals]], [[Cardinality of the Continuum]], [[Unordered Sum]], [[Equivalent Metrics]], [[Sigma-Field]], [[Borel Sigma-Algebra]], [[Product Sigma-Algebra]], [[Measure (Measure Theory)]], [[Outer Measure]], [[Carathéodory's Theorem]], [[Carathéodory Extension Theorem]], [[Lebesgue-Stieltjes Measure]], [[Lebesgue Measure]], [[Cantor Set]]
- Durrett (2019). *Probability: Theory and Examples* (5th ed.), §4.1. Cambridge University Press. [PDF](https://services.math.duke.edu/~rtd/PTE/PTE5_011119.pdf) — [[Conditional Jensen's Inequality]] (measure-theoretic conditional expectation; read after Folland's measure theory)
- Vitali (1905). *Sul problema della misura dei gruppi di punti di una retta*. Bologna: Tip. Gamberini e Parmeggiani. — [[Vitali Set]]
- Banach & Tarski (1924). *Sur la décomposition des ensembles de points en parties respectivement congruentes*. Fundamenta Mathematicae 6, 244–277. — [[Banach-Tarski Paradox]]
- Carathéodory (1914). *Über das lineare Maß von Punktmengen – eine Verallgemeinerung des Längenbegriffs*. Nachrichten der Gesellschaft der Wissenschaften zu Göttingen. — [[Carathéodory Measurable Set]], [[Carathéodory's Theorem]]
- Gödel (1940). *The Consistency of the Axiom of Choice and of the Generalized Continuum-Hypothesis with the Axioms of Set Theory*. Annals of Mathematics Studies 3, Princeton University Press. — [[Axiom of Choice]], [[Continuum Hypothesis]]
- Gödel (1947). *What Is Cantor's Continuum Problem?* American Mathematical Monthly 54(9). [doi:10.2307/2304370](https://doi.org/10.2307/2304370) — [[Continuum Hypothesis]]
- Cohen (1963). *The Independence of the Continuum Hypothesis*. PNAS 50(6). [doi:10.1073/pnas.50.6.1143](https://doi.org/10.1073/pnas.50.6.1143) — [[Continuum Hypothesis]], [[Axiom of Choice]]
- Cohen (1966). *Set Theory and the Continuum Hypothesis*. W. A. Benjamin. — [[Continuum Hypothesis]]
- Smullyan & Fitting (1996). *Set Theory and the Continuum Problem*. Oxford University Press. — [[Continuum Hypothesis]], [[Axiom of Choice]] (exposition of consistency and independence proofs)

## Real Analysis
- Rudin (1976). *Principles of Mathematical Analysis*, 3rd ed., Ch. 7: Sequences and Series of Functions. McGraw-Hill. — [[Sequence of Function Uniform Convergence]], [[Arzelà-Ascoli Theorem]], [[Stone-Weierstrass Theorem]], [[Space of Bounded Continuous Functions]]
- Cunningham (1967). *Taking Limits Under the Integral Sign*. Mathematics Magazine 40(4), 179–186. — [[Dominated Convergence Theorem]]
- Kestelman (1970). *Riemann Integration of Limit Functions*. American Mathematical Monthly 77(2), 182–187. — [[Dominated Convergence Theorem]]
- Stone (1948). *The Generalized Weierstrass Approximation Theorem*. Mathematics Magazine 21(4), 167–184. — [[Stone-Weierstrass Theorem]]

## Reinforcement Learning
- Jiang (2019, updated 2024). *MDP Preliminaries*. CS 542 lecture notes, UIUC. [PDF](https://nanjiang.cs.illinois.edu/files/cs542f22/note1.pdf) — [[Markov Decision Process]], [[Policy Iteration]], [[Value Iteration]], [[Linear Programming (Markov Decision Process)]]
- Puterman (1994). *Markov Decision Processes: Discrete Stochastic Dynamic Programming*. Wiley. — [[Markov Decision Process]], [[Optimal Policy]], [[Policy Improvement Theorem]], [[Bellman Optimality Operator]]
- Agarwal, Jiang, Kakade & Sun (2022). *Reinforcement Learning: Theory and Algorithms*. [rltheorybook.github.io](https://rltheorybook.github.io/) — [[Certainty-Equivalence Sample Complexity]]
- Bellman (1956). *Dynamic Programming and Lagrange Multipliers*. PNAS 42(10):767–769. — [[Bellman Optimality Equation]]
- Singh & Yee (1994). *An Upper Bound on the Loss from Approximate Optimal-Value Functions*. Machine Learning 16(3):227–233. — [[Approximate Greedy Policy Suboptimality Bound]]
- Kakade & Langford (2002). *Approximately Optimal Approximate Reinforcement Learning*. ICML. — [[Performance Difference Lemma]]
- Munos (2003). *Error Bounds for Approximate Policy Iteration*. ICML. — [[Policy Iteration Exponential Convergence]], [[Fitted Q-Iteration Error Bound]]
- Scherrer & Lesner (2012). *On the Use of Non-Stationary Policies for Stationary Infinite-Horizon Markov Decision Processes*. NeurIPS. — [[Value Iteration]], [[Non-Stationary Fitted Q-Iteration]]
- Tsitsiklis & Van Roy (1997). *An Analysis of Temporal-Difference Learning with Function Approximation*. IEEE Transactions on Automatic Control 42(5):674–690. [Semantic Scholar](https://www.semanticscholar.org/paper/An-Analysis-of-Temporal-Difference-Learning-with-Tsitsiklis-Roy/24da3011dfdefbdcee20d12ca3c2a348ad6f3aad) — [[Bellman Evaluation Operator]], [[Temporal-Difference Learning]]
- Jiang (2022). *Concentration Inequalities and Union Bound*. CS 542 lecture notes, UIUC. [PDF](https://nanjiang.cs.illinois.edu/files/cs542f22/note2.pdf) — [[Hoeffding's Inequality]], [[Multi-Armed Bandit]], [[Finite Hypothesis Class Generalization Bound]]
- Kakade (2011). *Hoeffding, Chernoff, Bennet, and Bernstein Bounds*. STAT 928 lecture notes, UPenn. — [[Bernstein's Inequality]]
- Auer, Cesa-Bianchi & Fischer (2002). *Finite-Time Analysis of the Multiarmed Bandit Problem*. Machine Learning 47(2–3):235–256. — [[Best-Arm Identification Lower Bound]], [[Multi-Armed Bandit]]
- Jiang (2025). *Notes on Tabular Methods*. CS 542 lecture notes, UIUC. [PDF](https://nanjiang.cs.illinois.edu/files/cs542f22/note3.pdf) — [[Certainty-Equivalence (Reinforcement Learning)]], [[Simulation Lemma]], [[Certainty-Equivalence Sample Complexity]]
- Azar, Munos & Kappen (2013). *Minimax PAC Bounds on the Sample Complexity of Reinforcement Learning with a Generative Model*. Machine Learning 91(3):325–349. — [[Certainty-Equivalence Sample Complexity]], [[Generative Model (Reinforcement Learning)]]
- Lattimore & Hutter (2012). *PAC Bounds for Discounted MDPs*. ALT. — [[Bellman Equation for Variance]]
- Kearns & Singh (2002). *Near-Optimal Reinforcement Learning in Polynomial Time*. Machine Learning 49(2–3):209–232. — [[Simulation Lemma]]
- Kearns, Mansour & Ng (2002). *A Sparse Sampling Algorithm for Near-Optimal Planning in Large Markov Decision Processes*. Machine Learning 49(2–3):193–208. — [[Sparse Sampling]]
- Krishnamurthy, Agarwal & Langford (2016). *PAC Reinforcement Learning with Rich Observations*. NeurIPS. [arXiv:1602.02722](https://arxiv.org/abs/1602.02722) — [[Best-Arm Identification Lower Bound]]
- Jiang (2018, updated 2025). *Notes on State Abstractions*. CS 542 lecture notes, UIUC. [PDF](https://nanjiang.cs.illinois.edu/files/cs542f22/note4.pdf) — [[State Abstraction]], [[Model-Irrelevant Abstraction]], [[State Abstraction Hierarchy Theorem]]
- Li, Walsh & Littman (2006). *Towards a Unified Theory of State Abstraction for MDPs*. ISAIM. — [[State Abstraction Hierarchy Theorem]], [[Pi-Star-Irrelevant Abstraction]], [[Q-Star-Irrelevant Abstraction]]
- Givan, Dean & Greig (2003). *Equivalence Notions and Model Minimization in Markov Decision Processes*. Artificial Intelligence 147(1):163–223. — [[Model-Irrelevant Abstraction]], [[Coarsest Bisimulation Uniqueness Theorem]]
- Ferns, Panangaden & Precup (2004). *Metrics for Finite Markov Decision Processes*. UAI. — [[Model-Irrelevant Abstraction]]
- Jiang, Kulesza & Singh (2015). *Abstraction Selection in Model-Based Reinforcement Learning*. ICML. [PMLR 37](https://proceedings.mlr.press/v37/jiang15.html) — [[State Abstraction Finite Sample Bound]]
- Jiang (2020, updated 2023). *Notes on Fitted Q-iteration*. CS 542 lecture notes, UIUC. [PDF](https://nanjiang.cs.illinois.edu/files/cs542f22/note5.pdf) — [[Fitted Q-Iteration]], [[Fitted Q-Iteration Error Bound]], [[Fitted Q-Iteration Fast Rate]], [[Non-Stationary Fitted Q-Iteration]]
- Antos, Szepesvári & Munos (2008). *Learning Near-Optimal Policies with Bellman-Residual Minimization Based Fitted Policy Iteration and a Single Sample Path*. Machine Learning 71(1):89–129. — [[Fitted Q-Iteration Error Bound]], [[Concentrability Coefficient]]
- Munos & Szepesvári (2008). *Finite-Time Bounds for Fitted Value Iteration*. JMLR 9:815–857. — [[Fitted Q-Iteration Error Bound]], [[Concentrability Coefficient]]
- Chen & Jiang (2019). *Information-Theoretic Considerations in Batch Reinforcement Learning*. ICML, PMLR 97:1042–1051. — [[Bellman Completeness]], [[Non-Stationary Bellman Error Performance Difference Bound]]
- Xie & Jiang (2020). *Q\* Approximation Schemes for Batch Reinforcement Learning: A Theoretical Comparison*. UAI, PMLR. — [[Bellman Error Performance Difference Bound]], [[Non-Stationary Fitted Q-Iteration]]
- Jiang (2023). *Notes on Importance Sampling and Policy Gradient*. CS 542 lecture notes, UIUC. [PDF](https://nanjiang.cs.illinois.edu/files/cs542f23/note6.pdf) — [[Importance Sampling]], [[Inverse Propensity Score Estimator]], [[Per-Step Importance Sampling]], [[Policy Gradient Theorem]], [[Natural Policy Gradient]]
- Precup, Sutton & Singh (2000). *Eligibility Traces for Off-Policy Policy Evaluation*. ICML. — [[Per-Trajectory Importance Sampling]], [[Per-Step Importance Sampling]]
- Precup (2000). *Temporal Abstraction in Reinforcement Learning*. PhD thesis, UMass Amherst. — [[Per-Step Importance Sampling]], [[Self-Normalized Importance Sampling]]
- Thomas (2015). *Safe Reinforcement Learning*. PhD thesis, UMass Amherst. — [[Self-Normalized Importance Sampling]]
- Thomas & Brunskill (2016). *Data-Efficient Off-Policy Policy Evaluation for Reinforcement Learning*. ICML. [arXiv:1604.00923](https://arxiv.org/abs/1604.00923) — [[Self-Normalized Importance Sampling]], [[Doubly Robust Estimator]]
- Dudík, Langford & Li (2011). *Doubly Robust Policy Evaluation and Learning*. ICML. [arXiv:1103.4601](https://arxiv.org/abs/1103.4601) — [[Doubly Robust Estimator]]
- Jiang & Li (2016). *Doubly Robust Off-policy Value Evaluation for Reinforcement Learning*. ICML, PMLR 48:652–661. [arXiv:1511.03722](https://arxiv.org/abs/1511.03722) — [[Doubly Robust Estimator]], [[Off-Policy Evaluation]], [[Per-Trajectory Importance Sampling]]
- Williams (1992). *Simple Statistical Gradient-Following Algorithms for Connectionist Reinforcement Learning*. Machine Learning 8(3–4):229–256. — [[REINFORCE]]
- Sutton, McAllester, Singh & Mansour (1999). *Policy Gradient Methods for Reinforcement Learning with Function Approximation*. NeurIPS 12. — [[Policy Gradient Theorem]]
- Konda & Tsitsiklis (2000). *Actor-Critic Algorithms*. NeurIPS 12. — [[Actor-Critic]]
- Cesa-Bianchi & Lugosi (2006). *Prediction, Learning, and Games*. Cambridge University Press. — [[Mirror Descent]]
- Agarwal, Kakade, Lee & Mahajan (2020). *Optimality and Approximation with Policy Gradient Methods in Markov Decision Processes*. COLT; JMLR 22 (2021). [arXiv:1908.00261](https://arxiv.org/abs/1908.00261) — [[Policy Gradient Stationary Point Suboptimality Bound]], [[Natural Policy Gradient Convergence Bound]]
- Xie, Cheng, Jiang, Mineiro & Agarwal (2021). *Bellman-Consistent Pessimism for Offline Reinforcement Learning*. NeurIPS. [arXiv:2106.06926](https://arxiv.org/abs/2106.06926) — [[Natural Policy Gradient Convergence Bound]], [[Performance Difference Bellman Error Decomposition]]
- Vemula, Song, Singh, Bagnell & Choudhury (2023). *The Virtues of Laziness in Model-Based RL: A Unified Objective and Algorithms*. ICML, PMLR 202:34978–35005. — [[Performance Difference Bellman Error Decomposition]]

## Cryo-EM

### Reviews
### Image Formation, Microscopy and Resolution
- Rosenthal & Henderson (2003). *Optimal Determination of Particle Orientation, Absolute Hand, and Contrast Loss in Single-Particle Electron Cryomicroscopy*. J. Mol. Biol. 333:721–742. [DOI](https://doi.org/10.1016/j.jmb.2003.07.013) — [[Rosenthal–Henderson Relation]], [[Handedness Ambiguity]], [[Fourier Shell Correlation]]
- Nakane et al. (2020). *Single-Particle Cryo-EM at Atomic Resolution*. Nature 587:152–156. [Link](https://www.nature.com/articles/s41586-020-2829-0) — [[Motion Correction]], [[Resolution (Cryo-EM)]]

### Micrograph Processing, Particle Picking and 2D Analysis
- Zhao, Shkolnisky & Singer (2016). *Fast Steerable Principal Component Analysis*. IEEE Trans. Computational Imaging 2(1). [DOI](https://doi.org/10.1109/TCI.2016.2514700) — $O(nL^3 + L^4)$ steerable PCA in a Fourier–Bessel basis. [[Steerable PCA]]
- *Artificial Intelligence in Cryo-EM Protein Particle Picking: Recent Advances and Remaining Challenges* (2025). Briefings in Bioinformatics 26(1). [Link](https://academic.oup.com/bib/article/26/1/bbaf011/7958312) — [[Particle Picking]], [[Open Problems in Cryo-EM]]
- *Structure from Noise: Confirmation Bias in Particle Picking in Structural Biology* (2025). [arXiv:2507.03951](https://arxiv.org/abs/2507.03951) — [[Einstein from Noise]], [[Open Problems in Cryo-EM]]

### Reconstruction, Pose Estimation and Preferred Orientation
- Singer (2011). *Angular Synchronization by Eigenvectors and Semidefinite Programming*. Applied and Computational Harmonic Analysis 30(1):20–36. [arXiv:0905.3174](https://arxiv.org/abs/0905.3174) — [[Rotation Synchronization]]
- Singer & Shkolnisky (2011). *Three-Dimensional Structure Determination from Common Lines in Cryo-EM by Eigenvectors and Semidefinite Programming*. SIAM J. Imaging Sci. 4(2):543–572. — [[Common Lines]], [[Rotation Synchronization]]
- Brubaker, Punjani & Fleet (2015). *Building Proteins in a Day: Efficient 3D Molecular Reconstruction*. CVPR. [arXiv:1504.03573](https://arxiv.org/abs/1504.03573) — importance sampling over poses. [[Iterative Refinement (Cryo-EM)]]
- Punjani, Rubinstein, Fleet & Brubaker (2017). *cryoSPARC: Algorithms for Rapid Unsupervised Cryo-EM Structure Determination*. Nature Methods 14(3). [Link](https://www.nature.com/articles/nmeth.4169) — SGD ab initio and branch-and-bound refinement. [[Ab Initio Reconstruction]], [[Iterative Refinement (Cryo-EM)]]
- Toader, Brubaker & Lederman (2025). *Efficient High-Resolution Refinement in Cryo-EM with Stochastic Gradient Descent*. Acta Cryst. D. [arXiv:2311.16100](https://arxiv.org/abs/2311.16100) — conditioning and preconditioned SGD. [[Iterative Refinement (Cryo-EM)]]
- Naydenova & Russo (2017). *Measuring the Effects of Particle Orientation to Improve the Efficiency of Electron Cryomicroscopy*. Nature Communications. [Link](https://www.nature.com/articles/s41467-017-00782-3) — [[Preferred Orientation]]

### Cryo-Electron Tomography
- Radermacher (1988). *Three-Dimensional Reconstruction of Single Particles from Random and Nonrandom Tilt Series*. J. Electron Microsc. Tech. 9:359–394. [DOI](https://onlinelibrary.wiley.com/doi/10.1002/jemt.1060090405) — [[Missing Wedge]]
- Tegunov, Xue, Dienemann, Cramer & Mahamid (2021). *Multi-Particle Cryo-EM Refinement with M Visualizes Ribosome–Antibiotic Complex at 3.5 Å in Cells*. Nature Methods 18:186–193. [Link](https://www.nature.com/articles/s41592-020-01054-7) — [[Cryo-Electron Tomography]]
- Lucas, Himes & Grigorieff (2023). *Baited Reconstruction with 2D Template Matching for High-Resolution Structure Determination in Vitro and in Vivo without Template Bias*. eLife. [bioRxiv](https://www.biorxiv.org/content/10.1101/2023.07.03.547552v2) — [[Open Problems in Cryo-EM]]

### Heterogeneity Analysis
- Katsevich, Katsevich & Singer (2015). *Covariance Matrix Estimation for the Cryo-EM Heterogeneity Problem*. SIAM J. Imaging Sci. 8(1):126–185. — [[Cryo-EM Covariance Estimation]]
- Andén, Katsevich & Singer (2015). *Covariance Estimation Using Conjugate Gradient for 3D Classification in Cryo-EM*. ISBI. [arXiv:1412.0985](https://arxiv.org/abs/1412.0985) — [[Cryo-EM Covariance Estimation]]
- Andén & Singer (2018). *Structural Variability from Noisy Tomographic Projections*. SIAM J. Imaging Sci. [DOI](https://doi.org/10.1137/17M1153509) — [[Cryo-EM Covariance Estimation]]
- Chen & Ludtke (2021). *Deep Learning-Based Mixed-Dimensional Gaussian Mixture Model for Characterizing Variability in Cryo-EM*. Nature Methods. [Link](https://www.nature.com/articles/s41592-021-01220-5) — [[Cryo-EM Volume Representations]]
- Zhong, Bepler, Berger & Davis (2021). *CryoDRGN: Reconstruction of Heterogeneous Cryo-EM Structures Using Neural Networks*. Nature Methods 18:176–185. [Link](https://www.nature.com/articles/s41592-020-01049-4) — [[Neural Heterogeneous Reconstruction]]
- Schwab, Kimanius, Burt, Dendooven & Scheres (2024). *DynaMight: Estimating Molecular Motions with Improved Reconstruction from Cryo-EM Images*. Nature Methods. [Link](https://www.nature.com/articles/s41592-024-02377-5) — [[Cryo-EM Volume Representations]], [[Open Problems in Cryo-EM]]
- Jeon et al. (2024). *CryoBench: Diverse and Challenging Datasets for the Heterogeneity Problem in Cryo-EM*. NeurIPS Datasets & Benchmarks. [arXiv:2408.05526](https://arxiv.org/abs/2408.05526) — [[Open Problems in Cryo-EM]]
- Dingeldein et al. (2025). *Amortized Template Matching of Molecular Conformations from Cryoelectron Microscopy Images Using Simulation-Based Inference*. PNAS 122(23). [DOI](https://www.pnas.org/doi/10.1073/pnas.2420158122) — [[Open Problems in Cryo-EM]]

### Sample Complexity, Orbit Recovery and Method of Moments
- Kam (1980). *The Reconstruction of Structure from Electron Micrographs of Randomly Oriented Particles*. J. Theor. Biol. 82:15–39. [DOI](https://doi.org/10.1016/0022-5193(80)90088-0) — [[Kam's Method]]
- Bhamre, Zhang & Singer. *Orthogonal Matrix Retrieval in Cryo-Electron Microscopy*. [arXiv:1412.0494](https://arxiv.org/abs/1412.0494) — [[Kam's Method]]
- Bendory, Boumal, Ma, Zhao & Singer (2018). *Bispectrum Inversion with Application to Multireference Alignment*. IEEE Trans. Signal Processing 66(4):1037–1050. [DOI](https://doi.org/10.1109/TSP.2017.2775591) — [[Bispectrum]], [[Multi-Reference Alignment]]
- Perry, Weed, Bandeira, Rigollet & Singer (2019). *The Sample Complexity of Multireference Alignment*. SIAM J. Math. Data Sci. 1(3):497–517. [arXiv:1707.00943](https://arxiv.org/abs/1707.00943) — $1/\mathrm{SNR}^3$ at low SNR for uniform shifts. [[Multi-Reference Alignment]], [[Orbit Recovery Sample Complexity]]
- Bandeira, Niles-Weed & Rigollet (2020). *Optimal Rates of Estimation for Multi-Reference Alignment*. Mathematical Statistics and Learning 2(1):25–75. [arXiv:1702.08546](https://arxiv.org/abs/1702.08546) — rates governed by the first distinguishing moment. [[Orbit Recovery Sample Complexity]]
- Abbe, Bendory, Leeb, Pereira, Sharon & Singer (2019). *Multireference Alignment Is Easier with an Aperiodic Translation Distribution*. IEEE Trans. Information Theory 65. [arXiv:1710.02793](https://arxiv.org/abs/1710.02793) — non-uniform distributions lower the needed moment order. [[Orbit Recovery Sample Complexity]]
- Bandeira, Blum-Smith, Kileel, Niles-Weed, Perry & Wein (2023; author list not checked). *Estimation under Group Actions: Recovering Orbits from Invariants*. Applied and Computational Harmonic Analysis. [arXiv:1712.10163](https://arxiv.org/abs/1712.10163) — invariant-theoretic framework for orbit recovery, including cryo-EM. [[Multi-Reference Alignment]], [[Orbit Recovery Sample Complexity]]
- Sharon, Kileel, Khoo, Landa & Singer (2020). *Method of Moments for 3D Single Particle Ab Initio Modeling with Non-Uniform Distribution of Viewing Angles*. Inverse Problems 36(4):044003. — [[Kam's Method]], [[Orbit Recovery Sample Complexity]]
- Bendory & Edidin (2024). *The Sample Complexity of Sparse Multireference Alignment and Single-Particle Cryo-Electron Microscopy*. SIAM J. Math. Data Sci. 6(2). [DOI](https://doi.org/10.1137/23M155685X) — $\omega(\sigma^4)$ for sparse structures. [[Orbit Recovery Sample Complexity]]
- Fan, Lederman, Sun, Wang & Xu (2024). *Maximum Likelihood for High-Noise Group Orbit Estimation and Single-Particle Cryo-EM*. Annals of Statistics 52(1):52–77. [DOI](https://doi.org/10.1214/23-AOS2292) — Fisher information and likelihood landscape in the high-noise regime; third moments locally identify generic signals. [[Orbit Recovery Sample Complexity]], [[Open Problems in Cryo-EM]]
- *Orbit Recovery under the Rigid Motions Group* (2025). [arXiv:2512.07405](https://arxiv.org/abs/2512.07405) — [[Orbit Recovery Sample Complexity]], [[Open Problems in Cryo-EM]]
- Bendory, Edidin, Katz, Kreymer & Sharon (2026). *Provable Orbit Recovery over SO(3) from the Non-Uniform Second Moment*. [arXiv:2602.20590](https://arxiv.org/abs/2602.20590) — [[Orbit Recovery Sample Complexity]], [[Kam's Method]], [[Open Problems in Cryo-EM]]
- *Group-Invariant Moments under Tomographic Projections* (2026). [arXiv:2604.08330](https://arxiv.org/abs/2604.08330) — [[Open Problems in Cryo-EM]]
- *Provable Method of Moments for Cryo-EM* (2026). [arXiv:2610.17892](https://arxiv.org/abs/2610.17892) — [[Orbit Recovery Sample Complexity]], [[Open Problems in Cryo-EM]]
- *Projected Multi-Reference Alignment* (2026). [arXiv:2605.25533](https://arxiv.org/abs/2605.25533); *Sample Complexity of Weak-Signal Latent-Variable Models* (2026). [arXiv:2610.24770](https://arxiv.org/abs/2610.24770) — [[Open Problems in Cryo-EM]]
- *Toward Single Particle Reconstruction without Particle Picking: Breaking the Detection Limit*. [arXiv:1810.00226](https://arxiv.org/abs/1810.00226) — autocorrelation analysis directly on micrographs. [[Multi-Target Detection]]
- *Expectation-Maximization for Structure Determination Directly from Cryo-EM Micrographs* (2023). [arXiv:2303.02157](https://arxiv.org/abs/2303.02157) — [[Open Problems in Cryo-EM]]
- *A Note on the Sample Complexity of Multi-Target Detection* (2025). [arXiv:2501.11980](https://arxiv.org/abs/2501.11980) — [[Multi-Target Detection]], [[Open Problems in Cryo-EM]]

### Representations, Priors and Uncertainty
- *CryoSplat: Gaussian Splatting for Cryo-EM Homogeneous Reconstruction* (2025). [arXiv:2508.04929](https://arxiv.org/abs/2508.04929) — [[Cryo-EM Volume Representations]]
- Zhou, Li, Yuan & Gu (2025). *CryoFM: A Flow-Based Foundation Model for Cryo-EM Densities*. ICLR. [arXiv:2410.08631](https://arxiv.org/abs/2410.08631) — [[MAP Refinement (Cryo-EM)]], [[Open Problems in Cryo-EM]]
- *Diffusion Priors for Bayesian 3D Reconstruction from Incomplete Measurements* (2024). [arXiv:2412.14897](https://arxiv.org/abs/2412.14897) — [[Open Problems in Cryo-EM]]
- *Sensitivity Analysis of Cryo-Electron Microscopy Reconstructions via the Log-Likelihood Hessian* (2024). [arXiv:2411.13263](https://arxiv.org/abs/2411.13263) — [[Open Problems in Cryo-EM]]
- Evans, Murad, Dingeldein, Cossio, Covino & Meila (2025). *Cryo-EM Images Are Intrinsically Low Dimensional*. PRX Life 3:033025. [DOI](https://doi.org/10.1103/txrb-fw3z) — [[Open Problems in Cryo-EM]]

### Structural Biology Context
- Jumper et al. (2021). *Highly Accurate Protein Structure Prediction with AlphaFold*. Nature 596:583–589. [Link](https://www.nature.com/articles/s41586-021-03819-2) — [[Macromolecule]]
