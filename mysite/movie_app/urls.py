from django.urls import path, include
from rest_framework import routers

from .views import (UserProfileViewSets, DirectorListViewSets,DirectorDetailViewSets, ActorListViewSets,ActorDetailViewSets ,
                    GenreViewSets, MovieListViewSets,
                    MovieDetailViewSets,MovieMomentsViewSets, MovieLanguageViewSets, ReviewListViewSets,ReviewDetailViewSets,
                    CountryViewSets, FavoriteViewSets, FavoriteItemViewSets, )


router = routers.DefaultRouter()
router.register('user_profile',UserProfileViewSets,basename='user_profile')
router.register('genre',GenreViewSets,basename='genre')
router.register('movie_moments',MovieMomentsViewSets,basename='movie_moments')
router.register('movie_language',MovieLanguageViewSets,basename='movie_language')
router.register('country',CountryViewSets,basename='country')
router.register('favorite',FavoriteViewSets,basename='favorite')
router.register('favorite_item',FavoriteItemViewSets,basename='favorite_item')


urlpatterns = [
    path('',include(router.urls)),
    path('movie/', MovieListViewSets.as_view(),name='movie-list'),
    path('movie/<int:pk>/', MovieDetailViewSets.as_view(),name='movie-detail'),

    path('director/', DirectorListViewSets.as_view(),name='director-list'),
    path('director/<int:pk>/', DirectorDetailViewSets.as_view(),name='director-detail'),

    path('actor/', ActorListViewSets.as_view(),name='actor-list'),
    path('actor/<int:pk>/',ActorDetailViewSets.as_view(),name='actor-detail'),

    path('review/', ReviewListViewSets.as_view(),name='review-list'),
    path('review/<int:pk>/',ReviewDetailViewSets.as_view(),name='review-detail'),


]


