/**
 * Copyright (c) 2023-present Plane Software, Inc. and contributors
 * SPDX-License-Identifier: AGPL-3.0-only
 * See the LICENSE file for details.
 */

import React from "react";
import { observer } from "mobx-react";
// plane imports
import { EntityDetailWidgetSection } from "@plane/blocks/entity-detail";
import { useTranslation } from "@plane/i18n";
import type { TIssueServiceType } from "@plane/types";
// hooks
import { useIssueDetail } from "@/hooks/store/use-issue-detail";
// local imports
import { WorklogsCollapsibleContent } from "./content";
import { WorklogsActionButton } from "./quick-action-button";
import { WorklogsTotal } from "./title";

type Props = {
  workspaceSlug: string;
  projectId: string;
  issueId: string;
  disabled?: boolean;
  issueServiceType: TIssueServiceType;
};

export const WorklogsCollapsible = observer(function WorklogsCollapsible(props: Props) {
  const { workspaceSlug, projectId, issueId, disabled = false, issueServiceType } = props;
  // i18n
  const { t } = useTranslation();
  // store hooks
  const { openWidgets, toggleOpenWidget } = useIssueDetail(issueServiceType);
  // derived values
  const isCollapsibleOpen = openWidgets.includes("worklogs");

  return (
    <EntityDetailWidgetSection
      title={t("worklogs.title")}
      isOpen={isCollapsibleOpen}
      onToggle={() => toggleOpenWidget("worklogs")}
      // The total, not an entry count, and kept visible while collapsed —
      // see WorklogsTotal.
      titleAccessory={<WorklogsTotal issueId={issueId} issueServiceType={issueServiceType} />}
      actions={!disabled ? <WorklogsActionButton issueServiceType={issueServiceType} disabled={disabled} /> : undefined}
    >
      <WorklogsCollapsibleContent
        workspaceSlug={workspaceSlug}
        projectId={projectId}
        issueId={issueId}
        disabled={disabled}
        issueServiceType={issueServiceType}
      />
    </EntityDetailWidgetSection>
  );
});
