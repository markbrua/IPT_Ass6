from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.db.models import Q
from django.contrib import messages

from .models import RecipePhoto


class GalleryListView(LoginRequiredMixin, ListView):
    model = RecipePhoto
    template_name = 'gallery/home.html'
    context_object_name = 'photos'
    paginate_by = 2

    def get_queryset(self):
        query = self.request.GET.get('q')

        photos = RecipePhoto.objects.filter(
            user=self.request.user
        ).order_by('-uploaded_at')

        if query:
            photos = photos.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query)
            )

        return photos


class RecipeCreateView(LoginRequiredMixin, CreateView):
    model = RecipePhoto

    fields = ['title', 'description', 'image']

    template_name = 'gallery/create.html'

    success_url = reverse_lazy('gallery_home')

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, "Photo uploaded successfully!")
        return super().form_valid(form)


class RecipeUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = RecipePhoto

    fields = ['title', 'description', 'image']

    template_name = 'gallery/edit.html'

    success_url = reverse_lazy('gallery_home')

    def test_func(self):
        photo = self.get_object()
        return photo.user == self.request.user


class RecipeDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = RecipePhoto

    template_name = 'gallery/delete.html'

    success_url = reverse_lazy('gallery_home')

    def test_func(self):
        photo = self.get_object()
        return photo.user == self.request.user