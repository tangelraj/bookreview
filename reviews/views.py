# reviews/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.db.models import Q
from .models import Book, Review
from .forms import SearchForm, ReviewForm
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('book-list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

class BookListView(ListView):
    model = Book
    template_name = 'reviews/book_list.html'
    context_object_name = 'books'
    paginate_by = 5

    def get_queryset(self):
        query = self.request.GET.get('query')
        if query:
            return Book.objects.filter(Q(title__icontains=query))
        return Book.objects.all()

class BookDetailView(DetailView):
    model = Book
    template_name = 'reviews/book_detail.html'
    context_object_name = 'book'

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_form.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.book = get_object_or_404(Book, pk=self.kwargs['pk'])

        # Send email
        send_mail(
            subject='New Review Added',
            message=f"Review for book '{form.instance.book.title}' by {self.request.user.username}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[self.request.user.email],
            fail_silently=True,
        )

        messages.success(self.request, "Review added successfully.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('book-detail', kwargs={'pk': self.kwargs['pk']})

class ReviewUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_form.html'

    def get_success_url(self):
        return reverse_lazy('book-detail', kwargs={'pk': self.object.book.pk})

    def test_func(self):
        return self.request.user == self.get_object().user

class ReviewDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Review
    template_name = 'reviews/review_confirm_delete.html'

    def get_success_url(self):
        return reverse_lazy('book-detail', kwargs={'pk': self.object.book.pk})

    def test_func(self):
        return self.request.user == self.get_object().user or self.request.user.is_staff
