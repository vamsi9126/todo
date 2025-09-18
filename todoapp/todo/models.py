from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title} - {'Completed' if self.completed else 'Pending'}"
        
    class Meta:
        ordering = ['-created_at']              
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'
        db_table = 'todo_tasks'
        indexes = [
            models.Index(fields=['completed', 'created_at'])
        ]
        constraints = [
            models.UniqueConstraint(fields=['title'], name='unique_task_title')
        ]