@login_required
def delete_post(request, post_id):
    """Удаление поста"""
    post = get_object_or_404(Post, id=post_id)
    
    # Проверка прав: только автор может удалять
    if request.user != post.author:
        return redirect('post_detail', id=post_id)
    
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Пост удален!')
        return redirect('profile', username=request.user.username)
    
    return render(request, 'blog/delete_post.html', {'post': post})


@login_required
def delete_comment(request, post_id, comment_id):
    """Удаление комментария"""
    comment = get_object_or_404(Comment, id=comment_id, post_id=post_id)
    
    # Проверка прав: только автор может удалять
    if request.user != comment.author:
        return redirect('post_detail', id=post_id)
    
    if request.method == 'POST':
        comment.delete()
        messages.success(request, 'Комментарий удален!')
    
    return redirect('post_detail', id=post_id)