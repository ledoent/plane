/**
 * Copyright (c) 2023-present Plane Software, Inc. and contributors
 * SPDX-License-Identifier: AGPL-3.0-only
 * See the LICENSE file for details.
 */

import React, { useState } from "react";
import { observer } from "mobx-react";
// plane imports
import { Avatar } from "@makeplane/propel/components/avatar";
import { Icon } from "@makeplane/propel/components/icon";
import { IconButton } from "@makeplane/propel/components/icon-button";
import { Tooltip } from "@makeplane/propel/components/tooltip";
import { DeleteOutline, EditOutline } from "@makeplane/propel/icons";
import { useTranslation } from "@plane/i18n";
import type { TIssueServiceType } from "@plane/types";
import { formatMinutesAsDuration, getFileURL, renderFormattedDate } from "@plane/utils";
// hooks
import { useIssueDetail } from "@/hooks/store/use-issue-detail";
import { usePlatformOS } from "@/hooks/use-platform-os";
import { useUser } from "@/hooks/store/user";
// local imports
import type { TWorklogOperations } from "./helper";
import { LogTimeForm } from "./log-time-form";

type Props = {
  worklogId: string;
  worklogOperations: TWorklogOperations;
  disabled: boolean;
  issueServiceType: TIssueServiceType;
};

export const WorklogItem = observer(function WorklogItem(props: Props) {
  const { worklogId, worklogOperations, disabled, issueServiceType } = props;
  // i18n
  const { t } = useTranslation();
  // store hooks
  const {
    worklog: { getWorklogById },
  } = useIssueDetail(issueServiceType);
  const { data: currentUser } = useUser();
  const { isMobile } = usePlatformOS();
  // state
  const [isEditing, setIsEditing] = useState(false);
  // derived values
  const worklog = getWorklogById(worklogId);

  if (!worklog) return null;

  // The API refuses an edit or delete from anyone but the author, so hiding the
  // control keeps the UI honest about what it will let you do.
  const isAuthor = !!currentUser?.id && currentUser.id === worklog.logged_by;
  const canModify = isAuthor && !disabled;
  const author = worklog.logged_by_detail;
  const authorName = author?.display_name ?? t("unknown_user");

  if (isEditing) {
    return (
      <LogTimeForm
        worklogOperations={worklogOperations}
        onClose={() => setIsEditing(false)}
        editing={{
          worklogId: worklog.id,
          duration: worklog.duration,
          loggedAt: worklog.logged_at,
          description: worklog.description ?? "",
        }}
      />
    );
  }

  return (
    <div
      className="group flex h-10 flex-shrink-0 items-center justify-between gap-3 rounded-lg border-[0.5px] border-subtle bg-surface-2 px-3 hover:bg-layer-1"
      data-testid="worklog-item"
    >
      <div className="flex min-w-0 flex-1 items-center gap-2.5">
        <span className="flex-shrink-0">
          <Avatar
            size="md"
            alt={authorName}
            fallback={authorName[0]?.toUpperCase()}
            src={author?.avatar_url ? getFileURL(author.avatar_url) : undefined}
          />
        </span>
        <span className="flex-shrink-0 text-body-xs-medium text-primary" data-testid="worklog-duration">
          {formatMinutesAsDuration(worklog.duration)}
        </span>
        <span className="flex-shrink-0 text-caption-sm-regular text-tertiary">
          {renderFormattedDate(worklog.logged_at)}
        </span>
        {worklog.description && (
          <Tooltip label={worklog.description} layout="stacked" disabled={isMobile}>
            <span className="w-0 flex-1 truncate text-caption-sm-regular text-tertiary">{worklog.description}</span>
          </Tooltip>
        )}
      </div>
      <div className="flex flex-shrink-0 items-center gap-1">
        <span className="text-caption-sm-regular text-placeholder">{authorName}</span>
        {/* Revealed on hover, and on keyboard focus so the controls are not
            mouse-only. */}
        {canModify && (
          <span className="flex items-center gap-1 opacity-0 transition-opacity group-hover:opacity-100 focus-within:opacity-100">
            <IconButton
              variant="ghost"
              size="sm"
              aria-label={t("worklogs.edit")}
              icon={<Icon icon={EditOutline} />}
              onClick={() => setIsEditing(true)}
              data-testid="worklog-edit"
            />
            <IconButton
              variant="ghost"
              size="sm"
              aria-label={t("worklogs.delete")}
              icon={<Icon icon={DeleteOutline} />}
              onClick={() => void worklogOperations.remove(worklogId)}
              data-testid="worklog-delete"
            />
          </span>
        )}
      </div>
    </div>
  );
});
