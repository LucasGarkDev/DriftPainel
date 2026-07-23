from app.domain.enums import AlertSeverity, DriftDecision


class AlertDecisionService:
    def severity_for_decision(self, decision: DriftDecision | str) -> AlertSeverity:
        value = DriftDecision(decision)
        if value == DriftDecision.RETRAIN:
            return AlertSeverity.CRITICAL
        if value == DriftDecision.MONITOR:
            return AlertSeverity.WARNING
        return AlertSeverity.INFO

    def message_for_decision(self, decision: DriftDecision | str) -> tuple[str, str]:
        value = DriftDecision(decision)
        if value == DriftDecision.RETRAIN:
            return (
                "Drift relevante detectado. Recomenda-se avaliar retreinamento do modelo.",
                "Revise as features severas, valide impacto em metricas de negocio e planeje retreino controlado.",
            )
        if value == DriftDecision.MONITOR:
            return (
                "Drift moderado detectado. Recomenda-se acompanhar as proximas execucoes.",
                "Aumente a frequencia de monitoramento e compare novas janelas antes de retreinar.",
            )
        return (
            "Nao foi identificado drift relevante. Continue monitorando.",
            "Mantenha o ciclo normal de acompanhamento e preserve os datasets versionados.",
        )
