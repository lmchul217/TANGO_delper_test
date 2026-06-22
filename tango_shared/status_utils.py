"""Shared status-reporting utilities for TANGO components."""

import requests

PROJECT_MANAGER_URL = 'http://projectmanager:8085/status_report'


def status_report(container_id, userid, project_id, info_model,
                  report_status="success",
                  url=PROJECT_MANAGER_URL,
                  final_status=None):
    """Report a container's status to the project manager and update the local DB.

    Args:
        container_id: identifier of the reporting container (e.g. "autonn", "necknas").
        userid: user who owns the project.
        project_id: project identifier.
        info_model: Django model class (or queryset manager) with
            ``objects.get(userid=..., project_id=...)``; the matched row's
            ``status`` and ``process_id`` fields are updated.
        report_status: status string sent to the project manager
            (default ``"success"``).
        url: project manager endpoint (default uses the Docker hostname).
        final_status: status value persisted to the local DB row.
            Defaults to ``"completed"`` when *report_status* is ``"success"``,
            otherwise mirrors *report_status*.
    """
    if final_status is None:
        final_status = "completed" if report_status == "success" else report_status

    try:
        headers = {'Content-Type': 'text/plain'}
        payload = {
            'container_id': container_id,
            'user_id': userid,
            'project_id': project_id,
            'status': report_status,
        }
        response = requests.get(url, headers=headers, params=payload)
        print(f"[{container_id} status_report] report = {report_status}, "
              f"response = {response.status_code}")

        info = info_model.objects.get(userid=userid, project_id=project_id)
        info.status = final_status
        info.process_id = ''
        info.save()
    except Exception as e:
        print(f"[{container_id} status_report] exception: {e}")
