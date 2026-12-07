
"""
NARD — Q-Learning Adaptation Agent

Academic Graduation Project
Public Illustrative Implementation

Copyright (c) 2026 NARD Project Team.
All rights reserved.

This module presents a generic Q-learning abstraction.

The original state representation, reward engineering,
exploration schedule, learner profiles, progression
criteria, and adaptive question selection are private.
"""

from typing import Hashable


class QLearningAdaptationAgent:
    """
    Illustrative tabular reinforcement learning agent.

    This implementation demonstrates the standard
    Q-learning update principle and does not reproduce
    the operational NARD learning policy.
    """

    def __init__(
        self,
        learning_rate: float,
        discount_factor: float
    ):
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor
        self.q_table = {}

    def get_q_value(
        self,
        state: Hashable,
        action: Hashable
    ) -> float:

        return self.q_table.get((state, action), 0.0)

    def update_q_value(
        self,
        state: Hashable,
        action: Hashable,
        reward: float,
        next_max_q: float
    ) -> float:
        """Apply the standard Q-learning update rule."""

        current_q = self.get_q_value(state, action)

        td_error = (
            reward
            + self.discount_factor * next_max_q
            - current_q
        )

        updated_q = (
            current_q
            + self.learning_rate * td_error
        )

        self.q_table[(state, action)] = updated_q

        return updated_q

    def select_adaptive_question(self):
        """
        The original adaptive selection policy
        is intentionally excluded.
        """

        raise NotImplementedError(
            "Proprietary adaptive learning policy "
            "is excluded from the public repository."
        )
