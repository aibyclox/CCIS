# Cognitive Cyber Immune System (CCIS) — Architectural Specification

## 1. Executive Research Summary

Traditional Identity and Access Management (IAM) systems operate on a binary perimeter premise: **valid credentials imply authorized, trustworthy intent**. When credentials are stolen via infostealers, adversary-in-the-middle (AiTM) phishing, or session token hijacking, conventional firewalls and rule-based detectors fail because authentication is formally valid.

The **Cognitive Cyber Immune System (CCIS)** introduces a biological immune analogy: recognizing that pathogens often possess legitimate host surface antigens, an effective immune response must distinguish **Self from Non-Self** through continuous dynamic behavioral contradiction rather than static perimeter checks.

---

## 2. Mathematical Formulations

### 2.1 The 7-Vector Behavioral Contradiction Engine

Given a sequence of session events $E = \{e_1, e_2, \dots, e_N\}$ observed under account $u \in U$ with learned profile $\mathcal{P}_u$, the overall contradiction score $\mathcal{C}(E, \mathcal{P}_u) \in [0, 100]$ is computed as:

$$\mathcal{C}(E, \mathcal{P}_u) = \sum_{k=1}^{7} w_k \cdot D_k(E, \mathcal{P}_u)$$

where $\sum_{k=1}^{7} w_k = 1.0$, and the 7 deviation dimensions $D_k$ are:

1. **Application Deviation ($D_{app}$)**:
   $$D_{app} = \frac{1}{|E|} \sum_{e \in E} \max\left(0, (1 - 2 \cdot f_u(app_e)) \times 20\right) \quad \text{for } app_e \in \mathcal{P}_u \quad [\text{else } 95.0]$$

2. **Resource Target Deviation ($D_{res}$)**:
   Weighted by intrinsic endpoint sensitivity $\sigma(res_e) \in [0.1, 1.0]$:
   $$D_{res} = \frac{1}{|E|} \sum_{e \in E} \left[45.0 + 55.0 \cdot \sigma(res_e)\right] \cdot \mathbb{I}(res_e \notin \mathcal{P}_u) + 5.0 \cdot \mathbb{I}(res_e \in \mathcal{P}_u)$$

3. **Action Deviation ($D_{act}$)**:
   $$D_{act} = \frac{1}{|E|} \sum_{e \in E} (1 - f_u(act_e)) \cdot 20.0 \cdot \mathbb{I}(act_e \in \mathcal{P}_u) + 90.0 \cdot \mathbb{I}(act_e \notin \mathcal{P}_u)$$

4. **Temporal Sequence Surprise ($D_{seq}$)**:
   Cross-entropy loss over LSTM recurrent transition probabilities:
   $$\mathcal{L}_{seq} = -\frac{1}{|E|-1} \sum_{t=1}^{|E|-1} \log P(e_{t+1} \mid e_1, \dots, e_t; \Theta_{LSTM})$$
   $$D_{seq} = \text{clip}\left(\mathcal{L}_{seq} \cdot 16.0, 0.0, 100.0\right)$$

5. **Temporal Working Hours Deviation ($D_{temp}$)**:
   Angular circular distance from typical login window $[H_{start}, H_{end}]$:
   $$D_{temp} = \text{clip}\left(\frac{\Delta_{circ}(t_e, [H_{start}, H_{end}])}{6.0} \times 100.0, 0.0, 100.0\right)$$

6. **Privilege Leap Deviation ($D_{priv}$)**:
   $$D_{priv} = \max_{e \in E} \begin{cases} 0.0 & priv_e \le priv_u^{allowed} \\ 55.0 & priv_e = priv_u^{allowed} + 1 \\ 98.0 & priv_e \ge priv_u^{allowed} + 2 \end{cases}$$

7. **Context & Origin Deviation ($D_{ctx}$)**:
   $$D_{ctx} = \frac{1}{|E|} \sum_{e \in E} \left(0.4 \cdot \mathbb{I}(dev_e \ne dev_u) \times 50.0 + 0.6 \cdot \text{Score}(loc_e)\right)$$

---

## 3. Attack Hypotheses & Counterfactual Synthesis

### 3.1 Competing Hypotheses Formulation
Unlike naive binary detectors, CCIS calibrates normalized posterior probabilities across 4 competing hypotheses:
- $\mathcal{H}_1$: Legitimate unusual activity (authorized role variation)
- $\mathcal{H}_2$: Compromised authenticated session (stolen session/credential lateral movement)
- $\mathcal{H}_3$: Automated / System process (high-velocity API execution)
- $\mathcal{H}_4$: Insider-like anomalous behavior (authorized endpoint, unauthorized data dump)

$$P(\mathcal{H}_i \mid E) = \frac{\exp(S(\mathcal{H}_i \mid E))}{\sum_{j=1}^{4} \exp(S(\mathcal{H}_j \mid E))}$$

### 3.2 Counterfactual Reasoning
The counterfactual engine answers:
$$\Delta \mathcal{C} = \mathcal{C}(E_{observed}) - \mathcal{C}(E_{counterfactual})$$
identifying the minimal intervention set that would restore the session to the user's learned baseline profile.

