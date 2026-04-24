from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Stations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    stream_url: Optional[str]=None
    is_live: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadStations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    stream_url: Optional[str]=None
    is_live: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tracks(BaseModel):
    station_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    artist: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTracks(BaseModel):
    station_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    artist: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Playlists(BaseModel):
    station_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    track_ids: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPlaylists(BaseModel):
    station_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    track_ids: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Shows(BaseModel):
    station_id: Optional[Union[int, float]]=None
    playlist_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadShows(BaseModel):
    station_id: Optional[Union[int, float]]=None
    playlist_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTracks(BaseModel):
    station_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    artist: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTracksId(BaseModel):
    id: Union[int, float] = Field(...)
    station_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    artist: Optional[str]=None
    file_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostShows(BaseModel):
    station_id: Optional[Union[int, float]]=None
    playlist_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutShowsId(BaseModel):
    id: Union[int, float] = Field(...)
    station_id: Optional[Union[int, float]]=None
    playlist_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlaylists(BaseModel):
    station_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    track_ids: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlaylistsId(BaseModel):
    id: Union[int, float] = Field(...)
    station_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    track_ids: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    stream_url: Optional[str]=None
    is_live: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStationsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    stream_url: Optional[str]=None
    is_live: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTracksIdQueryParams(BaseModel):
    """Query parameter validation for get_tracks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTracksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tracks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetShowsIdQueryParams(BaseModel):
    """Query parameter validation for get_shows_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShowsIdQueryParams(BaseModel):
    """Query parameter validation for delete_shows_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlaylistsIdQueryParams(BaseModel):
    """Query parameter validation for get_playlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlaylistsIdQueryParams(BaseModel):
    """Query parameter validation for delete_playlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStationsIdQueryParams(BaseModel):
    """Query parameter validation for get_stations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_stations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
