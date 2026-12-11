from __future__ import annotations

class CalibrationService:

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
            "ece": None,
            "brier_score": None,
            "note": (
                "ECE and Brier score require a labelled validation set. "
                "They are not estimated from confidence or stability scores "
                "and remain unavailable until labelled validation data is configured."
            ),
        }
