from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.http import HttpResponseForbidden
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from .forms import TicketForm
from .models import Ticket


class CampusLoginView(LoginView):
    template_name = "registration/login.html"
    redirect_authenticated_user = True


class CampusLogoutView(LogoutView):
    next_page = reverse_lazy("login")


class TicketListView(LoginRequiredMixin, ListView):
    model = Ticket
    template_name = "tickets/ticket_list.html"
    context_object_name = "tickets"
    ordering = ["-created_at"]

    def get_queryset(self):
        return Ticket.objects.select_related("category", "reporter").order_by("-created_at")


class TicketDetailView(LoginRequiredMixin, DetailView):
    model = Ticket
    template_name = "tickets/ticket_detail.html"
    context_object_name = "ticket"


class TicketCreateView(LoginRequiredMixin, CreateView):
    model = Ticket
    form_class = TicketForm
    template_name = "tickets/ticket_form.html"

    def form_valid(self, form):
        form.instance.reporter = self.request.user
        messages.success(self.request, "Your ticket has been submitted successfully.")
        return super().form_valid(form)


class TicketUpdateView(LoginRequiredMixin, UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = "tickets/ticket_form.html"

    def dispatch(self, request, *args, **kwargs):
        ticket = self.get_object()
        if ticket.reporter_id != request.user.id:
            return HttpResponseForbidden(
                "403 Forbidden: You can edit only tickets that you reported."
            )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, "Your ticket has been updated successfully.")
        return super().form_valid(form)
