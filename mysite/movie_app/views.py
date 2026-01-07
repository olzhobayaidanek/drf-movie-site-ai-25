from .models import (UserProfile,Director,Actor,Genre,Movie,MovieMoments,
                     MovieLanguage,Review,Country,Favorite,FavoriteItem)
from.serializers import (UserProfileSerializers,DirectorListSerializers,DirectorDetailSerializers,ActorListSerializers,
                          ActorDetailSerializers,GenreSerializers,MovieListSerializers,
                         MovieDetailSerializers,MovieMomentsSerializers,MovieLanguageSerializers,ReviewListSerializers,
                         ReviewDetailSerializers,CountrySerializers,
                         FavoriteSerializers,FavoriteItemSerializers)

from rest_framework import viewsets,generics,permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .filter import MovieFilter
from .pagination import MoviePagination
from .permissions import CheckMovieStatus






class UserProfileViewSets(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class DirectorListViewSets(generics.ListCreateAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



class DirectorDetailViewSets(generics.RetrieveUpdateDestroyAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



class ActorListViewSets(generics.ListCreateAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ActorDetailViewSets(generics.RetrieveUpdateDestroyAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]




class GenreViewSets(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class MovieListViewSets(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializers
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['movie_name']
    ordering_fields = ['created_at']
    filterset_class = MovieFilter
    pagination_class = MoviePagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]




class MovieDetailViewSets(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly,CheckMovieStatus]




class MovieMomentsViewSets(viewsets.ModelViewSet):
    queryset = MovieMoments.objects.all()
    serializer_class = MovieMomentsSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class MovieLanguageViewSets(viewsets.ModelViewSet):
    queryset = MovieLanguage.objects.all()
    serializer_class = MovieLanguageSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewListViewSets(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewListSerializers
    permission_classes = [permissions.IsAuthenticated]

class ReviewDetailViewSets(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewDetailSerializers
    permission_classes = [permissions.IsAuthenticated]




class CountryViewSets(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class FavoriteViewSets(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class FavoriteItemViewSets(viewsets.ModelViewSet):
    queryset = FavoriteItem.objects.all()
    serializer_class = FavoriteItemSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]




