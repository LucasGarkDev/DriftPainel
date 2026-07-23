from app.core.config import get_settings

settings = get_settings()


try:
    from celery import Celery
except ModuleNotFoundError:

    class _LocalResult:
        id = "local-sync"

    class _LocalTask:
        def __init__(self, fn):
            self.fn = fn
            self.__name__ = getattr(fn, "__name__", "local_task")

        def __call__(self, *args, **kwargs):
            return self.fn(*args, **kwargs)

        def delay(self, *args, **kwargs):
            self.fn(*args, **kwargs)
            return _LocalResult()

    class _LocalCelery:
        def task(self, *args, **kwargs):
            def decorator(fn):
                return _LocalTask(fn)

            return decorator

    celery_app = _LocalCelery()
else:
    celery_app = Celery(
        "driftpainel",
        broker=settings.celery_broker_url,
        backend=settings.celery_result_backend,
        include=["app.workers.drift_tasks"],
    )
    celery_app.conf.update(
        task_serializer="json",
        accept_content=["json"],
        result_serializer="json",
        timezone="UTC",
        enable_utc=True,
        task_always_eager=settings.celery_task_always_eager,
    )
