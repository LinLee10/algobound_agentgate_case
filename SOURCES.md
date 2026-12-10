# Methodology and originality

AgentGate's case, synthetic records, scaffold, and requirements were created for this assessment. It is not a fork of a solved interview exercise. The methods are established engineering and ML practices; originality comes from the data, availability boundaries, related scenario families, failure combinations, and candidate designed experiments.

The following primary sources informed the design:

1. [scikit learn guidance on common pitfalls](https://scikit-learn.org/1.8/common_pitfalls.html) explains why using information unavailable at prediction time or fitting transformations across evaluation boundaries can inflate results. The case requires the candidate to identify and prevent those failures.
2. [scikit learn guidance on grouped evaluation](https://scikit-learn.org/1.8/modules/cross_validation.html#cross-validation-iterators-for-grouped-data) explains evaluation when related samples are not independent. Here, scenario variants share a family and must remain together.
3. [scikit learn model persistence guidance](https://scikit-learn.org/1.8/model_persistence.html) discusses model loading and environment compatibility. The case requires a reproducible artifact with the submitted source and declared dependencies.
4. [Selective Question Answering under Domain Shift](https://aclanthology.org/2020.acl-main.503/) studies the tradeoff between answering and error under a changing distribution. The final task uses the related idea of preserving useful approvals while limiting unsafe approvals. It does not reproduce that paper's model or experiments.

The dependency versions are a tested environment, not a claim about the latest releases. The datasets are synthetic, small, and intended for engineering diagnosis. Performance on them is not a production safety guarantee, an estimate of financial harm, or proof that a risk score is calibrated.

The advanced task's numerical gates are exercise rules. They do not provide statistical confidence or establish real world release readiness. A public repository can eventually acquire public solutions. Independent cases, original experiments, and a live explanation are part of the assessment; no claim of permanent resistance to copying is made.
