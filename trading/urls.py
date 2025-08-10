from django.urls import path
from . import views

urlpatterns = [
    path('', views.trade_dashboard, name='trade.dashboard'),
    # path('incoming/', views.incoming_trades, name='trade.incoming'),
    # path('outgoing/', views.outgoing_trades, name='trade.outgoing'),
    # path('users/', views.browse_users, name='trade.browse'),
    path('send/<int:user_id>/', views.send_trade_request, name='trade.send'),
    path('accept/<int:trade_id>/', views.accept_trade, name='trade.accept'),
    path('reject/<int:trade_id>/', views.reject_trade, name='trade.reject'),

]
