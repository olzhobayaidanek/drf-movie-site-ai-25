from .models import(UserProfile,Director,Actor,Genre,Movie,MovieMoments,
                     MovieLanguage,Review,Country,Favorite,FavoriteItem)
from rest_framework import serializers




class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','username']

class DirectorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id','director_name']


class DirectorDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id','director_name','director_image','bio']

class ActorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id','actor_name']

class ActorDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id','actor_name','actor_image','bio']



class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'




class GenreSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'


class MovieListSerializers(serializers.ModelSerializer):
    country = CountrySerializers(many=True)
    genre = GenreSerializers(many=True)
    get_avg_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id','movie_image','movie_name','get_avg_rating','created_at','country','genre']


    def get_avg_rating(self,obj):
        return obj.get_avg_rating()




class MovieMomentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieMoments
        fields = ['id','movie_moments']


class MovieLanguageSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['id','language_name','movie_video']

class ReviewListSerializers(serializers.ModelSerializer):
    user = UserProfileSerializers
    class Meta:
        model = Review
        fields = ['id','movie','user','comments','starts']


class ReviewDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'user', 'comments', 'starts']





class MovieDetailSerializers(serializers.ModelSerializer):
    country = CountrySerializers(many=True)
    genre = GenreSerializers(many=True)
    director = DirectorListSerializers(many=True)
    actor = ActorListSerializers(many=True)
    movie_language = MovieLanguageSerializers(read_only=True, many=True)
    movie_moments = MovieMomentsSerializers(read_only=True,many=True)
    review_movie = ReviewListSerializers(read_only=True,many=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['id','movie_image','movie_trailer','movie_name','get_avg_rating','get_count_rating','status',
                  'created_at','country','genre','director',
                  'actor','description','movie_time','type_quality','release_date',
                  'movie_language','movie_moments','review_movie']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self,obj):
        return obj.get_count_rating()





class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'


class FavoriteItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'



