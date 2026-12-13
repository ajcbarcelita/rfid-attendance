from ninja import NinjaAPI

api = NinjaAPI(title="Attendance API")


@api.get("/health")
def health(request):
    return {"status": "ok"}
