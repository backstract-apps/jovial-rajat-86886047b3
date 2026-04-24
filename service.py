from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_tracks(request: Request, db: Session):

    query = db.query(models.Tracks)

    tracks_all = query.all()
    tracks_all = (
        [new_data.to_dict() for new_data in tracks_all] if tracks_all else tracks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tracks_all": tracks_all},
    }
    return res


async def get_tracks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tracks)
    query = query.filter(and_(models.Tracks.id == id))

    tracks_one = query.first()

    tracks_one = (
        (tracks_one.to_dict() if hasattr(tracks_one, "to_dict") else vars(tracks_one))
        if tracks_one
        else tracks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tracks_one": tracks_one},
    }
    return res


async def post_tracks(
    request: Request,
    db: Session,
    raw_data: schemas.PostTracks,
):
    station_id: Union[int, float] = raw_data.station_id
    title: str = raw_data.title
    artist: str = raw_data.artist
    file_url: str = raw_data.file_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "artist": artist,
        "file_url": file_url,
        "station_id": station_id,
        "created_at_dt": created_at_dt,
    }
    new_tracks = models.Tracks(**record_to_be_added)
    db.add(new_tracks)
    db.commit()
    db.refresh(new_tracks)
    tracks_inserted_record = new_tracks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tracks_inserted_record": tracks_inserted_record},
    }
    return res


async def put_tracks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTracksId,
):
    id: Union[int, float] = raw_data.id
    station_id: Union[int, float] = raw_data.station_id
    title: str = raw_data.title
    artist: str = raw_data.artist
    file_url: str = raw_data.file_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Tracks)
    query = query.filter(and_(models.Tracks.id == id))
    tracks_edited_record = query.first()

    if tracks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "artist": artist,
            "file_url": file_url,
            "station_id": station_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(tracks_edited_record, key, value)

        db.commit()

        db.refresh(tracks_edited_record)

        tracks_edited_record = (
            tracks_edited_record.to_dict()
            if hasattr(tracks_edited_record, "to_dict")
            else vars(tracks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tracks_edited_record": tracks_edited_record},
    }
    return res


async def delete_tracks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tracks)
    query = query.filter(and_(models.Tracks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tracks_deleted = record_to_delete.to_dict()
    else:
        tracks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tracks_deleted": tracks_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_shows(request: Request, db: Session):

    query = db.query(models.Shows)

    shows_all = query.all()
    shows_all = (
        [new_data.to_dict() for new_data in shows_all] if shows_all else shows_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shows_all": shows_all},
    }
    return res


async def get_shows_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Shows)
    query = query.filter(and_(models.Shows.id == id))

    shows_one = query.first()

    shows_one = (
        (shows_one.to_dict() if hasattr(shows_one, "to_dict") else vars(shows_one))
        if shows_one
        else shows_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shows_one": shows_one},
    }
    return res


async def post_shows(
    request: Request,
    db: Session,
    raw_data: schemas.PostShows,
):
    station_id: Union[int, float] = raw_data.station_id
    playlist_id: Union[int, float] = raw_data.playlist_id
    title: str = raw_data.title
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "station_id": station_id,
        "playlist_id": playlist_id,
        "created_at_dt": created_at_dt,
        "start_time_dt": start_time_dt,
    }
    new_shows = models.Shows(**record_to_be_added)
    db.add(new_shows)
    db.commit()
    db.refresh(new_shows)
    shows_inserted_record = new_shows.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shows_inserted_record": shows_inserted_record},
    }
    return res


async def put_shows_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutShowsId,
):
    id: Union[int, float] = raw_data.id
    station_id: Union[int, float] = raw_data.station_id
    playlist_id: Union[int, float] = raw_data.playlist_id
    title: str = raw_data.title
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Shows)
    query = query.filter(and_(models.Shows.id == id))
    shows_edited_record = query.first()

    if shows_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "station_id": station_id,
            "playlist_id": playlist_id,
            "created_at_dt": created_at_dt,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(shows_edited_record, key, value)

        db.commit()

        db.refresh(shows_edited_record)

        shows_edited_record = (
            shows_edited_record.to_dict()
            if hasattr(shows_edited_record, "to_dict")
            else vars(shows_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shows_edited_record": shows_edited_record},
    }
    return res


async def delete_shows_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Shows)
    query = query.filter(and_(models.Shows.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        shows_deleted = record_to_delete.to_dict()
    else:
        shows_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"shows_deleted": shows_deleted},
    }
    return res


async def get_playlists(request: Request, db: Session):

    query = db.query(models.Playlists)

    playlists_all = query.all()
    playlists_all = (
        [new_data.to_dict() for new_data in playlists_all]
        if playlists_all
        else playlists_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"playlists_all": playlists_all},
    }
    return res


async def get_playlists_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Playlists)
    query = query.filter(and_(models.Playlists.id == id))

    playlists_one = query.first()

    playlists_one = (
        (
            playlists_one.to_dict()
            if hasattr(playlists_one, "to_dict")
            else vars(playlists_one)
        )
        if playlists_one
        else playlists_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"playlists_one": playlists_one},
    }
    return res


async def post_playlists(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlaylists,
):
    station_id: Union[int, float] = raw_data.station_id
    name: str = raw_data.name
    track_ids: str = raw_data.track_ids
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "track_ids": track_ids,
        "station_id": station_id,
        "created_at_dt": created_at_dt,
    }
    new_playlists = models.Playlists(**record_to_be_added)
    db.add(new_playlists)
    db.commit()
    db.refresh(new_playlists)
    playlists_inserted_record = new_playlists.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"playlists_inserted_record": playlists_inserted_record},
    }
    return res


async def put_playlists_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlaylistsId,
):
    id: Union[int, float] = raw_data.id
    station_id: Union[int, float] = raw_data.station_id
    name: str = raw_data.name
    track_ids: str = raw_data.track_ids
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Playlists)
    query = query.filter(and_(models.Playlists.id == id))
    playlists_edited_record = query.first()

    if playlists_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "track_ids": track_ids,
            "station_id": station_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(playlists_edited_record, key, value)

        db.commit()

        db.refresh(playlists_edited_record)

        playlists_edited_record = (
            playlists_edited_record.to_dict()
            if hasattr(playlists_edited_record, "to_dict")
            else vars(playlists_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"playlists_edited_record": playlists_edited_record},
    }
    return res


async def delete_playlists_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Playlists)
    query = query.filter(and_(models.Playlists.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        playlists_deleted = record_to_delete.to_dict()
    else:
        playlists_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"playlists_deleted": playlists_deleted},
    }
    return res


async def get_stations(request: Request, db: Session):

    query = db.query(models.Stations)

    stations_all = query.all()
    stations_all = (
        [new_data.to_dict() for new_data in stations_all]
        if stations_all
        else stations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stations_all": stations_all},
    }
    return res


async def get_stations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Stations)
    query = query.filter(and_(models.Stations.id == id))

    stations_one = query.first()

    stations_one = (
        (
            stations_one.to_dict()
            if hasattr(stations_one, "to_dict")
            else vars(stations_one)
        )
        if stations_one
        else stations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stations_one": stations_one},
    }
    return res


async def post_stations(
    request: Request,
    db: Session,
    raw_data: schemas.PostStations,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    stream_url: str = raw_data.stream_url
    is_live: Union[int, float] = raw_data.is_live
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "is_live": is_live,
        "user_id": user_id,
        "stream_url": stream_url,
        "created_at_dt": created_at_dt,
    }
    new_stations = models.Stations(**record_to_be_added)
    db.add(new_stations)
    db.commit()
    db.refresh(new_stations)
    stations_inserted_record = new_stations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stations_inserted_record": stations_inserted_record},
    }
    return res


async def put_stations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStationsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    stream_url: str = raw_data.stream_url
    is_live: Union[int, float] = raw_data.is_live
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Stations)
    query = query.filter(and_(models.Stations.id == id))
    stations_edited_record = query.first()

    if stations_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_live": is_live,
            "user_id": user_id,
            "stream_url": stream_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(stations_edited_record, key, value)

        db.commit()

        db.refresh(stations_edited_record)

        stations_edited_record = (
            stations_edited_record.to_dict()
            if hasattr(stations_edited_record, "to_dict")
            else vars(stations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stations_edited_record": stations_edited_record},
    }
    return res


async def delete_stations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Stations)
    query = query.filter(and_(models.Stations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        stations_deleted = record_to_delete.to_dict()
    else:
        stations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stations_deleted": stations_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJvZGluZ2FoYXJhMkBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICJkYjFlZWExNmFiNWE0MDY3YWFmYTlkYmM4YTZjYmY3MCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJkYjFlZWExNmFiNWE0MDY3YWFmYTlkYmM4YTZjYmY3MCIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3NzY0NzE2MywgImV4cGlyeV90aW1lIjogMTc3NzY0NzE2M32pWvM39P18az_t6WCoR3yzJqRN9iN8KtWf4hQqX_EUfTZAHiaO_C1_9tR2FbKIgmbTK-7hC7YEPUUlxHdP51AD",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_4f0c22db7b8f4d038fbff7d810f2bee3",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """xrgpTLYWj1Bt9AnsTMH7_zCUkAhNbX61rzHRr709BKQ="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """xrgpTLYWj1Bt9AnsTMH7_zCUkAhNbX61rzHRr709BKQ="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """xrgpTLYWj1Bt9AnsTMH7_zCUkAhNbX61rzHRr709BKQ=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
