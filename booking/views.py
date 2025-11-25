from rest_framework import status, generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.db import transaction
from django.shortcuts import get_object_or_404

from .models import User, Movie, Show, Booking
from .serializers import (
    UserRegistrationSerializer, UserLoginSerializer, MovieSerializer,
    ShowSerializer, BookingSerializer, BookingCreateSerializer, BookingCancelSerializer
)

class UserRegistrationView(generics.CreateAPIView):
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'user': {
                'id': user.id,
                'email': user.email,
                'username': user.username
            }
        }, status=status.HTTP_201_CREATED)

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def user_login_view(request):
    serializer = UserLoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    email = serializer.validated_data['email']
    password = serializer.validated_data['password']
    
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response(
            {'error': 'Invalid credentials'}, 
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    if not user.check_password(password):
        return Response(
            {'error': 'Invalid credentials'}, 
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    refresh = RefreshToken.for_user(user)
    return Response({
        'refresh': str(refresh),
        'access': str(refresh.access_token),
        'user': {
            'id': user.id,
            'email': user.email,
            'username': user.username
        }
    })

class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [permissions.IsAuthenticated]

class ShowListView(generics.ListAPIView):
    serializer_class = ShowSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        movie_id = self.kwargs['movie_id']
        return Show.objects.filter(movie_id=movie_id)

class BookingCreateView(generics.CreateAPIView):
    serializer_class = BookingCreateSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_show(self):
        return get_object_or_404(Show, id=self.kwargs['show_id'])
    
    def create(self, request, *args, **kwargs):
        show = self.get_show()
        
        with transaction.atomic():
            show = Show.objects.select_for_update().get(id=show.id)
            
            serializer = self.get_serializer(data=request.data, context={'show': show})
            serializer.is_valid(raise_exception=True)
            
            seat_number = serializer.validated_data['seat_number']
            
            if Booking.objects.filter(
                show=show, 
                seat_number=seat_number, 
                status='booked'
            ).exists():
                return Response(
                    {'error': f'Seat {seat_number} is already booked'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if show.available_seats <= 0:
                return Response(
                    {'error': 'No available seats for this show'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            booking = Booking.objects.create(
                user=request.user,
                show=show,
                seat_number=seat_number,
                status='booked'
            )
            
            show.available_seats -= 1
            show.save()
        
        return Response(
            BookingSerializer(booking).data,
            status=status.HTTP_201_CREATED
        )

class BookingCancelView(generics.UpdateAPIView):
    serializer_class = BookingCancelSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Booking.objects.all()
    
    def update(self, request, *args, **kwargs):
        booking = self.get_object()
        
        if booking.user != request.user:
            return Response(
                {'error': 'You can only cancel your own bookings'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        if not serializer.validated_data['confirm']:
            return Response(
                {'error': 'Please confirm cancellation'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        with transaction.atomic():
            booking = Booking.objects.select_for_update().get(id=booking.id)
            show = Show.objects.select_for_update().get(id=booking.show.id)
            
            if booking.status == 'cancelled':
                return Response(
                    {'error': 'Booking is already cancelled'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            booking.status = 'cancelled'
            booking.save()
            
            show.available_seats += 1
            show.save()
        
        return Response(
            BookingSerializer(booking).data,
            status=status.HTTP_200_OK
        )

class UserBookingsListView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)