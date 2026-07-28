// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract EvidenceStorage {

    struct Evidence {
        string caseId;
        string evidenceId;
        string evidenceHash;
        string ipfsCid;
    }

    struct CustodyEvent {
        string evidenceId;
        string action;
        string officer;
        uint256 timestamp;
    }

    mapping(string => Evidence) public evidences;
    mapping(string => CustodyEvent[]) public custodyLogs;

    function storeEvidence(
        string memory caseId,
        string memory evidenceId,
        string memory evidenceHash,
        string memory ipfsCid,
        string memory officer
    ) public {
        evidences[evidenceId] = Evidence(
            caseId,
            evidenceId,
            evidenceHash,
            ipfsCid
        );

        custodyLogs[evidenceId].push(
            CustodyEvent(evidenceId, "UPLOAD", officer, block.timestamp)
        );
    }

    function addCustodyEvent(
        string memory evidenceId,
        string memory action,
        string memory officer
    ) public {
        custodyLogs[evidenceId].push(
            CustodyEvent(evidenceId, action, officer, block.timestamp)
        );
    }

    function getEvidence(
        string memory evidenceId
    )
    public
    view
    returns(
        string memory,
        string memory,
        string memory,
        string memory
    )
    {
        Evidence memory e = evidences[evidenceId];

        return (
            e.caseId,
            e.evidenceId,
            e.evidenceHash,
            e.ipfsCid
        );
    }

    function getCustodyCount(
        string memory evidenceId
    )
    public
    view
    returns(uint256)
    {
        return custodyLogs[evidenceId].length;
    }

    function getCustodyEvent(
        string memory evidenceId,
        uint256 index
    )
    public
    view
    returns(
        string memory,
        string memory,
        string memory,
        uint256
    )
    {
        CustodyEvent memory c = custodyLogs[evidenceId][index];

        return (
            c.evidenceId,
            c.action,
            c.officer,
            c.timestamp
        );
    }
}