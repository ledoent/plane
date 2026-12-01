/**
 * Copyright (c) 2023-present Plane Software, Inc. and contributors
 * SPDX-License-Identifier: AGPL-3.0-only
 * See the LICENSE file for details.
 */

import React, { cloneElement } from "react";
import { observer } from "mobx-react";
import { AddOutline } from "@makeplane/propel/icons";
import { Icon } from "@makeplane/propel/components/icon";
import { IconButton } from "@makeplane/propel/components/icon-button";
import { Tooltip } from "@makeplane/propel/components/tooltip";
// plane imports
import { useTranslation } from "@plane/i18n";
import type { TIssueServiceType } from "@plane/types";
// hooks
import { useIssueDetail } from "@/hooks/store/use-issue-detail";

type Props = {
  /** Rendered as the button itself; receives the click handler and `disabled`. */
  customButton?: React.ReactElement<React.ComponentPropsWithoutRef<"button">>;
  /** Hover label for `customButton`. */
  tooltip?: string;
  disabled?: boolean;
  issueServiceType: TIssueServiceType;
};

export const WorklogsActionButton = observer(function WorklogsActionButton(props: Props) {
  const { customButton, tooltip, disabled = false, issueServiceType } = props;
  // i18n
  const { t } = useTranslation();
  // store hooks
  const { toggleWorklogForm, toggleOpenWidget, openWidgets } = useIssueDetail(issueServiceType);

  const handleOnClick = (e: React.MouseEvent<HTMLButtonElement, MouseEvent>) => {
    e.preventDefault();
    e.stopPropagation();
    // Opening the form inside a collapsed widget would hide the thing the click
    // just asked for, so expand first. `setLastWidgetAction` would do it too,
    // but it collapses every other widget as a side effect — too heavy for a
    // click that only means "show me the form".
    if (!openWidgets.includes("worklogs")) toggleOpenWidget("worklogs");
    toggleWorklogForm(true);
  };

  if (customButton) {
    const button = cloneElement(customButton, { onClick: handleOnClick, disabled });
    return tooltip ? <Tooltip label={tooltip}>{button}</Tooltip> : button;
  }

  return (
    <IconButton
      type="button"
      variant="ghost"
      size="sm"
      aria-label={t("worklogs.log_time")}
      onClick={handleOnClick}
      disabled={disabled}
      icon={<Icon icon={AddOutline} />}
    />
  );
});
