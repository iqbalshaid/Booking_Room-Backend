from rest_framework import serializers
from .models import Room, OccupiedDate,RoomImage
from .models import User




class RoomImageSerializer(serializers.ModelSerializer): #ModelSerializer ka use jab hum karte hai jab hum koy vhi model is model foreign key use nhi karte hai dusre model ko include karne ke liye 
    #HyperlinkedRelatedField ka use hota hai url ko store karane ke liye
    room = serializers.HyperlinkedRelatedField(  
        view_name='room-detail',
        queryset=Room.objects.all()
    )
    image = serializers.SerializerMethodField()

    def get_image(self, obj):
        return obj.image.url  # Ensures the full URL is returned

    
    class Meta:
        model = RoomImage
        fields = ['id', 'image', 'caption','room',]




class OccupiedDateSerializer(serializers.HyperlinkedModelSerializer): #HyperLinkedModelSerializer ka use is model me foreign key use karke dusre model ko include karna
    room = serializers.HyperlinkedRelatedField(
        view_name='room-detail', #ye jo view_name hai oh view.py me jo class banta hai oh jaise class RoomDetail link karne ke liye
        queryset=Room.objects.all()
    )
    user = serializers.HyperlinkedRelatedField(
        view_name='user-detail',
        queryset=User.objects.all()
    )

    class Meta:
        model = OccupiedDate
        fields = ['url', 'id', 'room', 'user', 'date']


#jaise iske niche wale serializer me hum view_name use nhi kiye kyu ki view.py me sirf ek class ko hi target kar raha hai
#jab admi same class serializer view.py me multiple class ko target karta hai oh usko view_name ka use karna rehta hai
class RoomSerializer(serializers.HyperlinkedModelSerializer):
    occupiedDates = OccupiedDateSerializer(many=True,read_only=True)
    images = RoomImageSerializer(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['url', 'id', 'name', 'type', 'pricePerNight', 'currency', 'maxOccupancy','occupiedDates', 'description','images']





from django.contrib.auth.hashers import make_password
class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ['url', 'id', 'username','password','email','full_name']

      # Hash the password before saving     
    def validate_password(self, value):
        return make_password(value)
