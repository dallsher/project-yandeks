path('posts/<int:post_id>/delete/', views.delete_post, name='delete_post'),
path('posts/<int:post_id>/delete_comment/<int:comment_id>/', views.delete_comment, name='delete_comment'),