"""Calibration metrics: ECE, Brier score, reliability diagram.

These metrics describe how well a model's softmax probabilities align
with observed correctness. They are computed against a labelled
validation set.

This service is intentionally split from `ReliabilityService`:
reliability measures per-image *stability* (does the prediction
change under mild transforms?); calibration measures model-wide
*trustworthiness* (does an 80% confidence mean 80% accuracy on
similar inputs?).

A labelled validation set is not wired in yet, so only the README's
documented metrics are exposed.
"""
from __future__ import annotations


class CalibrationService:
    """Compute ECE, MCE, Brier score, and a reliability diagram.

    All methods are static and pure — pass them labelled validation data
    and they return a CalibrationReport.
    """

    @staticmethod
    def documented_model_metrics() -> dict:
        """Return the model metrics documented in the project README.

        These come from the supplied ResNet50 model's reported test
        evaluation (not recomputed here). They are surfaced as
        documentation only — the README explicitly notes they have
        not been independently verified and do not establish clinical
        validity. Never present them as guarantees for an individual
        prediction.
        """
        return {
            "source": (
                "Reported by the model's training pipeline; documented "
                "in the project README. Not independently verified and "
                "do not establish clinical validity."
            ),
            "test_accuracy": 0.7349,
            "macro_f1": 0.6167,
            "macro_auc": 0.9577,
            # The following are placeholders pending a held-out
            # labelled validation set. The view explicitly labels
            # them as 'pending' so we never claim a metric we did not
            # measure.
            "ece": None,
            "brier_score": None,
            "note": (
                "ECE and Brier score require a labelled validation set. "
                "They are not estimated from confidence or stability scores "
                "and remain unavailable until labelled validation data is configured."
            ),
        }
