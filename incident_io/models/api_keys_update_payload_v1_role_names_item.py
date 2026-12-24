from enum import StrEnum


class APIKeysUpdatePayloadV1RoleNamesItem(StrEnum):
    ACCESS_CONTROL_MANAGE = "access_control_manage"
    ACCESS_GRANTS_MANAGE = "access_grants_manage"
    ACCESS_GROUPS_MANAGE = "access_groups_manage"
    ACT_ON_BEHALF_OF_USERS = "act_on_behalf_of_users"
    AGENT_PRINCIPALS_MANAGE = "agent_principals_manage"
    API_KEYS_MANAGE = "api_keys_manage"
    AUDIT_LOGS_VIEWER = "audit_logs_viewer"
    CALL_TRANSCRIPTS_VIEWER = "call_transcripts_viewer"
    CATALOG_EDITOR = "catalog_editor"
    CATALOG_VIEWER = "catalog_viewer"
    CODE_VIEWER = "code_viewer"
    CONNECTOR_TOOLS_USE = "connector_tools_use"
    DOCUMENTS_VIEWER = "documents_viewer"
    ESCALATION_CREATOR = "escalation_creator"
    GLOBAL_ACCESS = "global_access"
    GLOSSARY_ENTRIES_MANAGE = "glossary_entries_manage"
    HEARTBEATS_PING = "heartbeats_ping"
    INCIDENT_ALERTS_LINK = "incident_alerts_link"
    INCIDENT_CREATOR = "incident_creator"
    INCIDENT_EDITOR = "incident_editor"
    INCIDENT_MEMBERSHIPS_EDITOR = "incident_memberships_editor"
    INCIDENT_WORKLOAD_PRIVATE_VIEWER = "incident_workload_private_viewer"
    INCIDENT_WORKLOAD_VIEWER = "incident_workload_viewer"
    INVESTIGATIONS_EDITOR = "investigations_editor"
    INVESTIGATION_DOWNLOAD = "investigation_download"
    MANAGE_SETTINGS = "manage_settings"
    NOTIFICATION_METHODS_MANAGE = "notification_methods_manage"
    NOTIFICATION_METHODS_UNREDACTED_VIEWER = "notification_methods_unredacted_viewer"
    ON_CALL_EDITOR = "on_call_editor"
    ON_CALL_VIEWER = "on_call_viewer"
    PAY_CONFIGS_EDITOR = "pay_configs_editor"
    PAY_CONFIGS_VIEWER = "pay_configs_viewer"
    PAY_REPORTS_EDITOR = "pay_reports_editor"
    PAY_REPORTS_VIEWER = "pay_reports_viewer"
    POLICIES_VIEWER = "policies_viewer"
    POLICY_FINDINGS_MANAGE = "policy_findings_manage"
    POSTMORTEMS_MANAGE = "postmortems_manage"
    POST_INCIDENT_FLOW_OPT_OUT = "post_incident_flow_opt_out"
    POST_INCIDENT_TASKS_EDITOR = "post_incident_tasks_editor"
    PRIVATE_ESCALATION_WORKFLOWS_EDITOR = "private_escalation_workflows_editor"
    PRIVATE_POLICIES_EDITOR = "private_policies_editor"
    PRIVATE_WORKFLOWS_EDITOR = "private_workflows_editor"
    READ_CONNECTOR_TOOLS_USE = "read_connector_tools_use"
    SCHEDULES_EDITOR = "schedules_editor"
    SCHEDULES_READER = "schedules_reader"
    SCHEDULE_OVERRIDES_EDITOR = "schedule_overrides_editor"
    SECRETS_MANAGE = "secrets_manage"
    SECRETS_USE = "secrets_use"
    SECURITY_SETTINGS_EDITOR = "security_settings_editor"
    STATUS_PAGE_PUBLISHER = "status_page_publisher"
    STATUS_PAGE_VIEWER = "status_page_viewer"
    TEAM_MEMBERSHIPS_MANAGE = "team_memberships_manage"
    TELEMETRY_DATA_SOURCE_UPDATE = "telemetry_data_source_update"
    TELEMETRY_QUERY_RESTRICTED = "telemetry_query_restricted"
    TELEMETRY_VIEWER = "telemetry_viewer"
    USERS_VIEWER = "users_viewer"
    USER_SESSIONS_REVOKE = "user_sessions_revoke"
    VIEWER = "viewer"
    WORKFLOWS_EDITOR = "workflows_editor"
    WORKFLOWS_VIEWER = "workflows_viewer"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "APIKeysUpdatePayloadV1RoleNamesItem":
        """Accept a value added to the API after this SDK was built."""
        if not isinstance(value, str):
            return super()._missing_(value)  # type: ignore[return-value]
        unknown = str.__new__(cls, value)
        unknown._name_ = value
        unknown._value_ = value
        return unknown
