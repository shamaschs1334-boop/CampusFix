from django.urls import path
from .views import (
    CampusLoginView,
    CampusLogoutView,
    TicketCreateView,
    TicketDetailView,
    TicketListView,
    TicketUpdateView,
)

urlpatterns = [
    path("accounts/login/", CampusLoginView.as_view(), name="login"),
    path("accounts/logout/", CampusLogoutView.as_view(), name="logout"),
    path("", TicketListView.as_view(), name="ticket_list"),
    path("tickets/new/", TicketCreateView.as_view(), name="ticket_create"),
    path("tickets/<int:pk>/", TicketDetailView.as_view(), name="ticket_detail"),
    path("tickets/<int:pk>/edit/", TicketUpdateView.as_view(), name="ticket_update"),
]
