from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView

# Auth Views
from api.views.AuthViews import Logout, Refresh
from api.views.AuthViews.Register import Register

# Workspace Views
from api.views.WorkspaceViews import (
    CreateWorkspace, DeleteWorkspace, GetWorkspace, 
    GetWorkspaceDetail, UpdateWorkspace
)

# Product Views
from api.views.ProductViews import (
    CreateProduct, DeleteProduct, GetProduct, 
    UpdateProduct, ProductFileUpload
)

# Project Views
from api.views.ProjectViews import (
    CreateProject, DeleteProject, GetProject, 
    UpdateProject, ProjectFileUpload, RunProject  # RunProject eklendi
)

# File Views
from api.views.FileViews import (
    GetFile, DownloadFile, ViewFile, DeleteFile
)

# Generation Views - YENİ EKLENEN
from api.views.GenerationViews import (
    CheckGeneration, ResultGeneration
)

urlpatterns = [
    # ==================== AUTHENTICATION ENDPOINTS ====================
    path('auth/register/', Register.as_view(), name='register'),
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', Refresh.as_view(), name='token_refresh'),
    path('auth/logout/', Logout.as_view(), name='logout'),
    
    # ==================== WORKSPACE ENDPOINTS ====================
    # Workspace CRUD
    path('workspaces/', GetWorkspace.as_view(), name='get-workspaces'),
    path('workspaces/<int:workspace_id>/', GetWorkspaceDetail.as_view(), name='get-workspace-detail'),
    path('workspaces/create/', CreateWorkspace.as_view(), name='create-workspace'),
    path('workspaces/<int:workspace_id>/update/', UpdateWorkspace.as_view(), name='update-workspace'),
    path('workspaces/<int:workspace_id>/delete/', DeleteWorkspace.as_view(), name='delete-workspace'),
    
    # ==================== PRODUCT ENDPOINTS ====================
    # Product CRUD
    path('products/', GetProduct.as_view(), name='get-products'),
    path('products/<int:product_id>/', GetProduct.as_view(), name='get-product-detail'),
    path('workspaces/<int:workspace_id>/products/create/', CreateProduct.as_view(), name='create-product'),
    path('products/<int:product_id>/update/', UpdateProduct.as_view(), name='update-product'),
    path('products/<int:product_id>/delete/', DeleteProduct.as_view(), name='delete-product'),
    
    # Product File Upload
    path('workspaces/<int:workspace_id>/products/<int:product_id>/files/upload/', ProductFileUpload.as_view(), name='upload-file-to-product'),
    
    # ==================== PROJECT ENDPOINTS ====================
    # Project CRUD
    path('projects/', GetProject.as_view(), name='get-projects'),
    path('projects/<int:project_id>/', GetProject.as_view(), name='get-project-detail'),
    path('workspaces/<int:workspace_id>/products/<int:product_id>/projects/create/', CreateProject.as_view(), name='create-project'),
    path('projects/<int:project_id>/update/', UpdateProject.as_view(), name='update-project'),
    path('projects/<int:project_id>/delete/', DeleteProject.as_view(), name='delete-project'),
    
    # Project File Upload
    path('workspaces/<int:workspace_id>/products/<int:product_id>/projects/<int:project_id>/files/upload/', ProjectFileUpload.as_view(), name='upload-file-to-project'),
    
    # Project Run - YENİ EKLENEN
    path('projects/<int:project_id>/run/', RunProject.as_view(), name='run-project'),
    
    # ==================== GENERATION ENDPOINTS ====================
    # Generation Management - YENİ EKLENEN
    path('generations/', CheckGeneration.as_view(), name='get-generations'),
    path('generations/<int:generation_id>/', CheckGeneration.as_view(), name='get-generation-detail'),
    path('generations/<int:generation_id>/result/', ResultGeneration.as_view(), name='get-generation-result'),
    
    # Filtered Generation Lists - YENİ EKLENEN
    path('workspaces/<int:workspace_id>/generations/', CheckGeneration.as_view(), name='get-workspace-generations'),
    path('workspaces/<int:workspace_id>/products/<int:product_id>/generations/', CheckGeneration.as_view(), name='get-product-generations'),
    path('workspaces/<int:workspace_id>/products/<int:product_id>/projects/<int:project_id>/generations/', CheckGeneration.as_view(), name='get-project-generations'),
    
    # ==================== FILE ENDPOINTS ====================
    # File Management
    path('files/', GetFile.as_view(), name='get-files'),
    path('files/<int:file_id>/', GetFile.as_view(), name='get-file-detail'),
    path('files/<int:file_id>/download/', DownloadFile.as_view(), name='download-file'),
    path('files/<int:file_id>/view/', ViewFile.as_view(), name='view-file'),
    path('files/<int:file_id>/delete/', DeleteFile.as_view(), name='delete-file'),
    
    # Filtered File Lists
    path('workspaces/<int:workspace_id>/files/', GetFile.as_view(), name='get-workspace-files'),
    path('workspaces/<int:workspace_id>/products/<int:product_id>/files/', GetFile.as_view(), name='get-product-files'),
    path('workspaces/<int:workspace_id>/products/<int:product_id>/projects/<int:project_id>/files/', GetFile.as_view(), name='get-project-files'),
]