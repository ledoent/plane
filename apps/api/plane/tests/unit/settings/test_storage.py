# Copyright (c) 2023-present Plane Software, Inc. and contributors
# SPDX-License-Identifier: AGPL-3.0-only
# See the LICENSE file for details.

import os
from unittest.mock import Mock, patch
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from plane.settings.storage import S3Storage


@pytest.mark.unit
class TestS3StorageSignedURLExpiration:
    """Test the configurable signed URL expiration in S3Storage"""

    @patch.dict(os.environ, {}, clear=True)
    @patch("plane.settings.storage.boto3")
    def test_default_expiration_without_env_variable(self, mock_boto3):
        """Test that default expiration is 3600 seconds when env variable is not set"""
        # Mock the boto3 client
        mock_boto3.client.return_value = Mock()

        # Create S3Storage instance without SIGNED_URL_EXPIRATION env variable
        storage = S3Storage()

        # Assert default expiration is 3600
        assert storage.signed_url_expiration == 3600

    @patch.dict(os.environ, {"SIGNED_URL_EXPIRATION": "30"}, clear=True)
    @patch("plane.settings.storage.boto3")
    def test_custom_expiration_with_env_variable(self, mock_boto3):
        """Test that expiration is read from SIGNED_URL_EXPIRATION env variable"""
        # Mock the boto3 client
        mock_boto3.client.return_value = Mock()

        # Create S3Storage instance with SIGNED_URL_EXPIRATION=30
        storage = S3Storage()

        # Assert expiration is 30
        assert storage.signed_url_expiration == 30

    @patch.dict(os.environ, {"SIGNED_URL_EXPIRATION": "300"}, clear=True)
    @patch("plane.settings.storage.boto3")
    def test_custom_expiration_multiple_values(self, mock_boto3):
        """Test that expiration works with different custom values"""
        # Mock the boto3 client
        mock_boto3.client.return_value = Mock()

        # Create S3Storage instance with SIGNED_URL_EXPIRATION=300
        storage = S3Storage()

        # Assert expiration is 300
        assert storage.signed_url_expiration == 300

    @patch.dict(
        os.environ,
        {
            "AWS_ACCESS_KEY_ID": "test-key",
            "AWS_SECRET_ACCESS_KEY": "test-secret",
            "AWS_S3_BUCKET_NAME": "test-bucket",
            "AWS_REGION": "us-east-1",
        },
        clear=True,
    )
    @patch("plane.settings.storage.boto3")
    def test_generate_presigned_post_uses_default_expiration(self, mock_boto3):
        """Test that generate_presigned_post uses the configured default expiration"""
        # Mock the boto3 client and its response
        mock_s3_client = Mock()
        mock_s3_client.generate_presigned_post.return_value = {
            "url": "https://test-url.com",
            "fields": {},
        }
        mock_boto3.client.return_value = mock_s3_client

        # Create S3Storage instance
        storage = S3Storage()

        # Call generate_presigned_post without explicit expiration
        storage.generate_presigned_post("test-object", "image/png", 1024)

        # Assert that the boto3 method was called with the default expiration (3600)
        mock_s3_client.generate_presigned_post.assert_called_once()
        call_kwargs = mock_s3_client.generate_presigned_post.call_args[1]
        assert call_kwargs["ExpiresIn"] == 3600

    @patch.dict(
        os.environ,
        {
            "AWS_ACCESS_KEY_ID": "test-key",
            "AWS_SECRET_ACCESS_KEY": "test-secret",
            "AWS_S3_BUCKET_NAME": "test-bucket",
            "AWS_REGION": "us-east-1",
            "SIGNED_URL_EXPIRATION": "60",
        },
        clear=True,
    )
    @patch("plane.settings.storage.boto3")
    def test_generate_presigned_post_uses_custom_expiration(self, mock_boto3):
        """Test that generate_presigned_post uses custom expiration from env variable"""
        # Mock the boto3 client and its response
        mock_s3_client = Mock()
        mock_s3_client.generate_presigned_post.return_value = {
            "url": "https://test-url.com",
            "fields": {},
        }
        mock_boto3.client.return_value = mock_s3_client

        # Create S3Storage instance with SIGNED_URL_EXPIRATION=60
        storage = S3Storage()

        # Call generate_presigned_post without explicit expiration
        storage.generate_presigned_post("test-object", "image/png", 1024)

        # Assert that the boto3 method was called with custom expiration (60)
        mock_s3_client.generate_presigned_post.assert_called_once()
        call_kwargs = mock_s3_client.generate_presigned_post.call_args[1]
        assert call_kwargs["ExpiresIn"] == 60

    @patch.dict(
        os.environ,
        {
            "AWS_ACCESS_KEY_ID": "test-key",
            "AWS_SECRET_ACCESS_KEY": "test-secret",
            "AWS_S3_BUCKET_NAME": "test-bucket",
            "AWS_REGION": "us-east-1",
        },
        clear=True,
    )
    @patch("plane.settings.storage.boto3")
    def test_generate_presigned_url_uses_default_expiration(self, mock_boto3):
        """Test that generate_presigned_url uses the configured default expiration"""
        # Mock the boto3 client and its response
        mock_s3_client = Mock()
        mock_s3_client.generate_presigned_url.return_value = "https://test-url.com"
        mock_boto3.client.return_value = mock_s3_client

        # Create S3Storage instance
        storage = S3Storage()

        # Call generate_presigned_url without explicit expiration
        storage.generate_presigned_url("test-object")

        # Assert that the boto3 method was called with the default expiration (3600)
        mock_s3_client.generate_presigned_url.assert_called_once()
        call_kwargs = mock_s3_client.generate_presigned_url.call_args[1]
        assert call_kwargs["ExpiresIn"] == 3600

    @patch.dict(
        os.environ,
        {
            "AWS_ACCESS_KEY_ID": "test-key",
            "AWS_SECRET_ACCESS_KEY": "test-secret",
            "AWS_S3_BUCKET_NAME": "test-bucket",
            "AWS_REGION": "us-east-1",
            "SIGNED_URL_EXPIRATION": "30",
        },
        clear=True,
    )
    @patch("plane.settings.storage.boto3")
    def test_generate_presigned_url_uses_custom_expiration(self, mock_boto3):
        """Test that generate_presigned_url uses custom expiration from env variable"""
        # Mock the boto3 client and its response
        mock_s3_client = Mock()
        mock_s3_client.generate_presigned_url.return_value = "https://test-url.com"
        mock_boto3.client.return_value = mock_s3_client

        # Create S3Storage instance with SIGNED_URL_EXPIRATION=30
        storage = S3Storage()

        # Call generate_presigned_url without explicit expiration
        storage.generate_presigned_url("test-object")

        # Assert that the boto3 method was called with custom expiration (30)
        mock_s3_client.generate_presigned_url.assert_called_once()
        call_kwargs = mock_s3_client.generate_presigned_url.call_args[1]
        assert call_kwargs["ExpiresIn"] == 30

    @patch.dict(
        os.environ,
        {
            "AWS_ACCESS_KEY_ID": "test-key",
            "AWS_SECRET_ACCESS_KEY": "test-secret",
            "AWS_S3_BUCKET_NAME": "test-bucket",
            "AWS_REGION": "us-east-1",
            "SIGNED_URL_EXPIRATION": "30",
        },
        clear=True,
    )
    @patch("plane.settings.storage.boto3")
    def test_explicit_expiration_overrides_default(self, mock_boto3):
        """Test that explicit expiration parameter overrides the default"""
        # Mock the boto3 client and its response
        mock_s3_client = Mock()
        mock_s3_client.generate_presigned_url.return_value = "https://test-url.com"
        mock_boto3.client.return_value = mock_s3_client

        # Create S3Storage instance with SIGNED_URL_EXPIRATION=30
        storage = S3Storage()

        # Call generate_presigned_url with explicit expiration=120
        storage.generate_presigned_url("test-object", expiration=120)

        # Assert that the boto3 method was called with explicit expiration (120)
        mock_s3_client.generate_presigned_url.assert_called_once()
        call_kwargs = mock_s3_client.generate_presigned_url.call_args[1]
        assert call_kwargs["ExpiresIn"] == 120


@pytest.mark.unit
class TestS3StorageDefaultStorage:
    """S3Storage is STORAGES["default"]; FileField saves go through S3Boto3Storage._save.

    ``__init__`` never called ``super().__init__()``, so ``location`` was missing and
    every direct file upload raised ``AttributeError: 'S3Storage' object has no
    attribute 'location'``.
    """

    @patch("plane.settings.storage.boto3")
    def test_base_storage_attributes_are_initialised(self, mock_boto3):
        mock_boto3.client.return_value = Mock()

        storage = S3Storage()

        assert storage.location == ""
        assert storage._normalize_name("ws/file.png") == "ws/file.png"

    @patch("plane.settings.storage.boto3")
    def test_filefield_uploads_carry_no_acl(self, mock_boto3, settings):
        """No ACL is sent, even when the AWS_DEFAULT_ACL setting names one."""
        settings.AWS_DEFAULT_ACL = "public-read"

        storage = S3Storage()
        upload = SimpleUploadedFile("a.png", b"x", content_type="image/png")

        assert storage.default_acl is None
        assert "ACL" not in storage._get_write_parameters("ws/a.png", upload)


@pytest.mark.unit
class TestS3StorageObjectMetadata:
    """``get_object_metadata`` returns None for a missing object without reporting it."""

    @pytest.mark.parametrize("code, logged", [("404", False), ("NoSuchKey", False), ("403", True)])
    @patch("plane.settings.storage.log_exception")
    @patch("plane.settings.storage.boto3")
    def test_missing_object_is_not_logged(self, mock_boto3, mock_log, code, logged):
        from botocore.exceptions import ClientError

        client = Mock()
        client.head_object.side_effect = ClientError({"Error": {"Code": code}}, "HeadObject")
        mock_boto3.client.return_value = client

        assert S3Storage().get_object_metadata("ws/missing.png") is None
        assert mock_log.called is logged


# ── MEAS fork: GCSStorage ───────────────────────────────────────────────────


@pytest.mark.unit
class TestGCSSigningEmailResolution:
    """The signing identity is where the subtle Workload Identity 'default' bug
    lives: signing as "default" is an IAM 400, so resolution must not accept it."""

    def test_explicit_env_override_wins(self):
        from plane.settings.storage import GCSStorage

        creds = Mock(service_account_email="adc@proj.iam.gserviceaccount.com")
        with patch.dict(os.environ, {"GS_SIGNING_SA": "explicit@proj.iam.gserviceaccount.com"}):
            assert GCSStorage._resolve_signing_email(creds) == "explicit@proj.iam.gserviceaccount.com"

    def test_uses_adc_identity_when_no_override(self):
        from plane.settings.storage import GCSStorage

        creds = Mock(service_account_email="adc@proj.iam.gserviceaccount.com")
        with patch.dict(os.environ, {}, clear=True):
            assert GCSStorage._resolve_signing_email(creds) == "adc@proj.iam.gserviceaccount.com"

    @patch(
        "plane.settings.storage._metadata_service_account_email",
        return_value="bound@proj.iam.gserviceaccount.com",
    )
    def test_falls_back_to_metadata_when_default(self, mock_metadata):
        from plane.settings.storage import GCSStorage

        creds = Mock(service_account_email="default")
        with patch.dict(os.environ, {}, clear=True):
            assert GCSStorage._resolve_signing_email(creds) == "bound@proj.iam.gserviceaccount.com"
        mock_metadata.assert_called_once()


@pytest.mark.unit
class TestGCSCredentialCaching:
    """Credentials resolve once per process, not once per request.

    Views construct a storage object inside the request handler, so anything
    done in __init__ runs per request — and under Workload Identity resolving
    the signing identity means a blocking call to the metadata server.
    """

    def setup_method(self):
        from plane.settings import storage

        storage._GCS_CREDENTIALS_CACHE.clear()

    teardown_method = setup_method

    @patch("plane.settings.storage.google.auth.default")
    def test_adc_discovery_runs_once_across_calls(self, mock_default):
        from plane.settings.storage import _gcs_credentials

        mock_default.return_value = (Mock(service_account_email="sa@proj.iam.gserviceaccount.com"), "proj")

        first_creds, first_email = _gcs_credentials()
        second_creds, second_email = _gcs_credentials()

        mock_default.assert_called_once()
        assert first_creds is second_creds
        assert first_email == second_email == "sa@proj.iam.gserviceaccount.com"

    @patch("plane.settings.storage._metadata_service_account_email")
    @patch("plane.settings.storage.google.auth.default")
    def test_metadata_server_is_not_polled_per_call(self, mock_default, mock_metadata):
        """The Workload Identity path is the expensive one — pin it explicitly."""
        from plane.settings.storage import _gcs_credentials

        mock_default.return_value = (Mock(service_account_email="default"), "proj")
        mock_metadata.return_value = "bound@proj.iam.gserviceaccount.com"

        for _ in range(3):
            _, email = _gcs_credentials()
            assert email == "bound@proj.iam.gserviceaccount.com"

        mock_metadata.assert_called_once()


@pytest.mark.unit
class TestBackendSelection:
    """USE_GCS rebinds the S3Storage symbol; the whole app depends on it."""

    def test_gcs_is_not_selected_by_default(self):
        import importlib

        from plane.settings import storage

        with patch.dict(os.environ, {}, clear=True):
            reloaded = importlib.reload(storage)
            assert reloaded.S3Storage is reloaded.S3Boto3Storage.__subclasses__()[0] or issubclass(
                reloaded.S3Storage, reloaded.S3Boto3Storage
            )
            assert not issubclass(reloaded.S3Storage, reloaded.GoogleCloudStorage)

    def test_use_gcs_swaps_the_symbol(self):
        import importlib

        from plane.settings import storage

        with patch.dict(os.environ, {"USE_GCS": "1"}):
            reloaded = importlib.reload(storage)
            assert reloaded.S3Storage is reloaded.GCSStorage

        # Restore the module for any test importing it afterwards.
        with patch.dict(os.environ, {}, clear=True):
            importlib.reload(storage)

    def test_other_values_do_not_enable_gcs(self):
        import importlib

        from plane.settings import storage

        for value in ("0", "true", "yes", ""):
            with patch.dict(os.environ, {"USE_GCS": value}):
                reloaded = importlib.reload(storage)
                assert reloaded.S3Storage is not reloaded.GCSStorage, value

        with patch.dict(os.environ, {}, clear=True):
            importlib.reload(storage)

    def test_delete_files_reports_failure_as_false_like_s3(self):
        """Callers should not need to know which backend they are talking to."""
        from plane.settings.storage import GCSStorage

        gcs = GCSStorage.__new__(GCSStorage)
        gcs._gbucket = Mock()
        gcs._gbucket.delete_blobs.side_effect = RuntimeError("boom")

        assert GCSStorage.delete_files(gcs, ["a", "b"]) is False


def _bare_gcs():
    """A GCSStorage with no ADC discovery and a mocked bucket."""
    from plane.settings.storage import GCSStorage

    gcs = GCSStorage.__new__(GCSStorage)
    gcs.signed_url_expiration = 3600
    gcs._gbucket = Mock()
    gcs._signing = lambda: {"service_account_email": "sa@proj.iam.gserviceaccount.com", "access_token": "tok"}
    return gcs


@pytest.mark.unit
class TestGCSPresignedURLContentType:
    """GCS must apply the same inline/attachment rule as upstream's S3Storage.

    Upstream (v1.5.0, GHSA-59h7 et al.) started passing ``content_type`` to
    ``generate_presigned_url`` from the asset views. Without the parameter the
    GCS backend raised TypeError — a 500 on every avatar, cover and logo — and
    without the rule an uploaded HTML or SVG would render inline on the
    bucket's origin.
    """

    def _signed_kwargs(self, gcs):
        blob = gcs._gbucket.blob.return_value
        blob.generate_signed_url.assert_called_once()
        return blob.generate_signed_url.call_args.kwargs

    def test_signature_matches_s3_storage(self):
        """Every keyword a view can pass to S3Storage is accepted by GCSStorage."""
        import inspect

        from plane.settings import storage

        # The upstream class, whichever way the module-level name is bound.
        s3_classes = [c for c in storage.S3Boto3Storage.__subclasses__() if c.__module__ == storage.__name__]
        assert s3_classes
        gcs_params = list(inspect.signature(storage.GCSStorage.generate_presigned_url).parameters)
        for s3_class in s3_classes:
            assert gcs_params == list(inspect.signature(s3_class.generate_presigned_url).parameters)

    @pytest.mark.parametrize("content_type", ["image/png", "image/jpeg", "image/webp", "IMAGE/PNG; charset=binary"])
    def test_safe_image_is_inline_with_pinned_type(self, content_type):
        gcs = _bare_gcs()

        gcs.generate_presigned_url("ws/a.png", disposition="inline", filename="a.png", content_type=content_type)

        kwargs = self._signed_kwargs(gcs)
        assert kwargs["response_disposition"] == "inline; filename*=UTF-8''a.png"
        assert kwargs["response_type"] == content_type.split(";")[0].strip().lower()
        # The request-side content_type must never carry the MIME type.
        assert "content_type" not in kwargs

    @pytest.mark.parametrize(
        "content_type",
        ["text/html", "image/svg+xml", "application/javascript", "application/pdf", "", None, 42],
    )
    def test_anything_else_is_forced_to_attachment(self, content_type):
        gcs = _bare_gcs()

        gcs.generate_presigned_url("ws/x", disposition="inline", filename="x.html", content_type=content_type)

        kwargs = self._signed_kwargs(gcs)
        assert kwargs["response_disposition"] == "attachment; filename*=UTF-8''x.html"
        assert kwargs["response_type"] is None

    def test_attachment_request_stays_attachment_even_for_images(self):
        gcs = _bare_gcs()

        gcs.generate_presigned_url("ws/a.png", disposition="attachment", filename="a.png", content_type="image/png")

        kwargs = self._signed_kwargs(gcs)
        assert kwargs["response_disposition"].startswith("attachment;")
        assert kwargs["response_type"] is None

    def test_callers_without_content_type_still_work(self):
        """The attachment download views pass no content_type at all."""
        gcs = _bare_gcs()

        gcs.generate_presigned_url(object_name="ws/r.pdf", disposition="attachment", filename="r.pdf")

        assert self._signed_kwargs(gcs)["response_disposition"] == "attachment; filename*=UTF-8''r.pdf"

    @pytest.mark.parametrize("filename", [None, "", 123, ["a"]])
    def test_non_string_or_empty_filename_gets_a_random_name(self, filename):
        """Asset names are client-editable; the upstream rule applies to GCS too."""
        gcs = _bare_gcs()

        gcs.generate_presigned_url("ws/a.png", filename=filename, content_type="image/png")

        value = self._signed_kwargs(gcs)["response_disposition"]
        assert value.startswith("inline; filename*=UTF-8''")
        assert len(value.split("''", 1)[1]) == 32

    def test_missing_object_metadata_is_not_logged(self):
        from google.api_core.exceptions import NotFound

        gcs = _bare_gcs()
        gcs._gbucket.blob.return_value.reload.side_effect = NotFound("gone")

        with patch("plane.settings.storage.log_exception") as mock_log:
            assert gcs.get_object_metadata("ws/missing.png") is None
        mock_log.assert_not_called()
