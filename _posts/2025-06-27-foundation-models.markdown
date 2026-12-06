---
layout: distill
image: /public/img/posts/foundation-models.svg
title:  "Foundation Models, The AI Frontier"
subtitle: >
  What would help a model learn from fewer examples, plan before acting,
  and check its answers? A 2025 talk on foundation models and Software 3.0.
description: "Why general-purpose models still struggle to learn efficiently, plan, and use external evidence, and what those limits mean for software."
date:   2025-06-27 10:05:45
categories:
- software
tags:
- machinelearning
- deeplearning
comments: true
---

<div class="l-body" markdown="1">

A **foundation model** is trained broadly and reused across multiple tasks rather than built for just one. In this 2025 talk I ask what that reuse makes possible and where the models still struggle. I look at three practical questions: how to learn from less data, how to test possible actions before taking them, and how to use evidence the model did not memorize during training. I then use Andrej Karpathy's term **Software 3.0** for a way of building applications around models that take instructions in ordinary language.

</div><!-- /.l-body -->

<figure class="l-middle">
  <div class="fig-box" style="background:#fff; padding:0; overflow:hidden;">
    <iframe src="https://docs.google.com/presentation/d/1_Wpuu3_g8BLN7v9-3BOezjSV2Ccw4idSyptlGcweV8g/embed?start=false&loop=false&delayms=1000"
            style="display:block; width:100%; aspect-ratio: 960 / 569; border:0;"
            allowfullscreen mozallowfullscreen webkitallowfullscreen></iframe>
  </div>
  <figcaption>
    <strong class="figure-label"></strong>
    Slides from the talk, covering the limitations of foundation models and proposals for addressing them.
    Use the arrow keys to navigate, or expand to full screen.
  </figcaption>
</figure>

<div class="l-body" markdown="1">

## The Problem Landscape

### How much experience does learning take?

**Sample efficiency** asks how much experience a learner needs to acquire a capability. A child learns from continuous sensory experience, while a large language model (LLM) is often measured in discrete pieces of text. The talk uses a rough estimate of one petabyte ($10^{15}$ bytes) of childhood visual input to show how much information that experience could contain. It is not a like-for-like comparison with GPT-4 training data: the two kinds of input are measured differently, and the [GPT-4 report](https://arxiv.org/abs/2303.08774) does not give a training-data total from which to compute a ratio.

### Data Availability Ceiling

If the supply of useful human-written text grows more slowly than demand for it in model training, adding more text alone has limits. **Multimodal models** learn from more than one type of input, such as text, images, and audio. The question is whether those extra sources help a model learn relationships it would not see in text alone.

### Autoregressive Limits: Error Cascades

An **autoregressive** model generates one token, or piece of a sequence, at a time, using its own previous outputs as context. An early mistake can pull later predictions off course. Yann LeCun argues that extending this strategy does not by itself provide the kind of planning needed for general intelligence. A proposed alternative is to predict the consequences of candidate actions before choosing one.

<aside>
LeCun's <em>JEPA</em> family (Joint-Embedding Predictive Architecture) is a
concrete proposal in this direction: predict learned features (a latent representation) rather than reconstructing each raw detail of the input, such as every pixel.
</aside>

## Predictive world models: testing an action before taking it

A **world model** is an internal predictor of how a situation may change. One proposed use is to compare possible outcomes before acting. That makes planning testable: does predicting a consequence actually improve the choice, or does it merely produce a plausible story about what might happen?

## Variable computation: spending more effort on harder questions

**Adaptive computation** means letting a system vary the effort it spends on each request. For example, an easy question might get an immediate answer while a hard one gets several chances to compare candidate answers or use a tool. The trade-off is whether the extra effort buys enough accuracy to justify the extra time and cost.

## Memory & Retrieval-Augmented Generation (RAG)

**Retrieval-augmented generation** (RAG) fetches relevant passages from an external collection before asking the model to answer. Updating that collection can refresh the evidence without retraining the model. The answer can still be wrong if the search retrieves the wrong material or the model misuses it.

## The Power of Tokenization

**Tokenization** turns an input into pieces a model can process. A text piece might be a word or part of one; an image model can use small regions of pixels. Different inputs do not need to use identical pieces. Combining text, images, or audio means learning representations that can work together.

## Software 3.0: The Evolution of Development

Andrej Karpathy's framing is the cleanest summary of where we are:

- **Software 1.0** — developers explicitly write algorithms.
- **Software 2.0** — developers curate data and train models; weights replace
  hand-coded logic.
- **Software 3.0** — large language models are general-purpose platforms,
  programmed via natural language.

In this framing, developers can try an instruction, observe behavior, and revise it without writing a new rule for every case. The work shifts toward defining good tests, choosing what information the model can use, and checking when it goes wrong.

## The language model as an operating-system analogy

One way to think about a model-driven application is to compare it to an operating system. The model helps decide what task to do next or which service to ask for information. The surrounding software still has to run those services, store information, and enforce permissions. This division makes several practical questions matter:

- **Reliability** — checking unsupported answers against evidence and limiting the effects of any code the model runs.
- **Security & Privacy** — preventing untrusted text from redirecting the model’s instructions or exposing private data.
- **Governance & Compliance** — recording decisions and tracking what material can be used or credited.
- **Sustainability** — reducing computational cost and environmental impact.
- **Ethical Alignment** — ensuring models produce safe, unbiased, ethically sound outputs.

## The Hopeful Future

Foundation models promise immense opportunities for collaboration between
humans and AI — new roles, enhanced creativity, multiplied productivity.
But responsible, ethical stewardship is what determines whether these tools
become a positive force at scale.

Foundation models and Software 3.0 together represent an exciting AI frontier,
blending technological innovation with human ingenuity to shape a future where
technology complements and enhances what people can do.

</div><!-- /.l-body -->

<!-- ── References ── -->
<div class="d-article" style="padding-top:0;">
<div class="l-body d-references">
<h2>References &amp; Further Reading</h2>
<ol>
  <li>
    R. Bommasani et al. (2021).
    <em>On the Opportunities and Risks of Foundation Models.</em>
    Stanford CRFM. <a href="https://arxiv.org/abs/2108.07258">arXiv:2108.07258</a>
  </li>
  <li>
    OpenAI (2023). <em>GPT-4 Technical Report.</em>
    <a href="https://arxiv.org/abs/2303.08774">arXiv:2303.08774</a>
  </li>
  <li>
    A. Karpathy. <em>Software 2.0.</em> Medium (2017).
  </li>
  <li>
    Y. LeCun (2022). <em>A Path Towards Autonomous Machine Intelligence.</em>
    <a href="https://openreview.net/forum?id=BZ5a1r-kVsf">OpenReview</a>
  </li>
  <li>
    3Blue1Brown. <em>Neural Networks</em> series (YouTube).
  </li>
</ol>
</div>
</div>
