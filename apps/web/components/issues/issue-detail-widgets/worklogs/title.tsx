/**
 * Copyright (c) 2023-present Plane Software, Inc. and contributors
 * SPDX-License-Identifier: AGPL-3.0-only
 * See the LICENSE file for details.
 */

import React from "react";
import { observer } from "mobx-react";
// plane imports
import type { TIssueServiceType } from "@plane/types";
import { formatMinutesAsDuration } from "@plane/utils";
// hooks
import { useIssueDetail } from "@/hooks/store/use-issue-detail";

type Props = {
  issueId: string;
  issueServiceType: TIssueServiceType;
};

/**
 * The widget's indicator. The total is the number people came for, so it
 * stands in for the entry count the other widgets show — twelve entries is not
 * information, "6h 30m" is. It sits in the section's title accessory slot so
 * it stays visible while the section is collapsed.
 */
export const WorklogsTotal = observer(function WorklogsTotal(props: Props) {
  const { issueId, issueServiceType } = props;
  // store hooks
  const {
    worklog: { getTotalDurationByIssueId },
  } = useIssueDetail(issueServiceType);

  return (
    <span className="text-body-xs-medium text-tertiary" data-testid="worklogs-total">
      {formatMinutesAsDuration(getTotalDurationByIssueId(issueId))}
    </span>
  );
});
