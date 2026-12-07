# NARD | Adaptive Game-Based Learning System

**An AI-Driven Adaptive Educational Game for Children with Developmental Dyscalculia Using Rule-Based Personalization and Reinforcement Learning**

`Artificial Intelligence` `Reinforcement Learning` `Educational Technology` 

## Overview

NARD is an AI-driven adaptive game-based learning system developed as a university graduation project to support children with developmental dyscalculia.

The system combines rule-based cognitive difficulty estimation and reinforcement learning to provide personalized mathematical learning experiences that adapt to individual learner performance.

NARD integrates a child-friendly iOS application with an adaptive learning framework and a progress-monitoring dashboard for parents and teachers.

## Project Motivation

Children with developmental dyscalculia experience difficulties in numerical comprehension, mathematical reasoning, and basic arithmetic operations.

NARD was developed to address the limitations of conventional educational approaches by providing an interactive, personalized, and low-pressure learning environment.

## Project Objectives

- Develop an adaptive educational environment for children in Grades 1–6.
- Estimate mathematical question difficulty using cognitive features.
- Personalize question selection through reinforcement learning.
- Support gradual mathematical skill development.
- Enable parents and teachers to monitor learning progress.

## Technical Architecture

The system incorporates two complementary computational components:

### Rule-Based Cognitive Difficulty Estimation

A structured rule-based approach that analyzes mathematical word problems through linguistic, numerical, and cognitive characteristics to estimate their initial difficulty levels.

### Reinforcement Learning

A Q-learning-based adaptive framework that adjusts question difficulty according to learner responses and performance throughout the learning process.

The proprietary integration mechanism connecting these components is not included in this public repository.

## Dataset Development

A structured synthetic dataset of 600 mathematical word problems was developed across six grade levels and four learning domains.

The dataset was designed to support bilingual mathematical learning and adaptive question selection.

Dataset generation, validation procedures, and the underlying datasets are retained privately.

## Experimental Evaluation

The system was evaluated through dataset validation and simulated learner interactions.

Evaluation focused on:

- Mathematical validity
- Semantic consistency
- Grade-level alignment
- Dataset redundancy
- Difficulty-dependent response accuracy
- Adaptive reward behavior
- Learning stability

The reported results represent computational experiments and simulated learner profiles rather than clinical validation with children.

## Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Natural Language Processing | spaCy, NLTK |
| Data Processing | Pandas, NumPy |
| Adaptive Learning | Q-Learning |
| Research Prototyping | Streamlit |
| Mobile Application | SwiftUI |
| Backend Infrastructure | Firebase, Google Cloud Run |
| Visualization | Matplotlib, Seaborn |
| Interface Design | Figma |

## Repository Scope

This repository serves as a public academic and technical portfolio documenting selected aspects of the NARD graduation project.

It contains limited illustrative implementations and high-level technical documentation. It does not contain the complete operational system.

Proprietary algorithms, model integration mechanisms, datasets, application source code, deployment configurations, and implementation-specific parameters are intentionally excluded.

## Project Status

- University graduation project
- Functional research prototype
- Local and controlled development environment
- Not publicly released
- Not available for public deployment

## Sustainable Development Alignment

NARD supports the objectives of United Nations Sustainable Development Goal 4: Quality Education, and aligns with Saudi Vision 2030 through inclusive and technology-driven educational innovation.

## Intellectual Property

© 2026 NARD Project Team. All rights reserved.

This repository is provided for academic documentation and portfolio review purposes only.

No open-source license is granted. Access to this repository does not constitute permission to reproduce, redistribute, modify, commercialize, or incorporate its contents into another project, except where permitted by applicable law or platform terms.

The complete system and its proprietary components remain private.

## Acknowledgments

NARD was developed as a collaborative university graduation project. Recognition is extended to all project contributors and academic supervisors involved in its development.
