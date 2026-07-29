// SPDX-License-Identifier: Apache-2.0
pragma solidity ^0.8.24;

/// @title ModelBench core interfaces (Phase 1 stubs — not production)
/// @notice Codifies the on-chain surface area from the project plan.

interface IValidatorRegistry {
    enum Tier {
        Apprentice,
        Journeyman,
        Master,
        Elder
    }

    function register(address validator) external;
    function stake(uint256 amount) external;
    function endorse(address endorsee) external;
    function reputationOf(address validator) external view returns (uint256);
    function tierOf(address validator) external view returns (Tier);
}

interface IBenchmarkRegistry {
    function approveHarness(bytes32 imageDigest, string calldata version) external;
    function isApproved(bytes32 imageDigest) external view returns (bool);
}

interface ISubmissionPool {
    function commit(
        bytes32 modelFingerprint,
        bytes32 harnessDigest,
        bytes32 commitmentHash
    ) external;

    function reveal(
        bytes32 modelFingerprint,
        bytes32 resultHash,
        bytes32 nonce,
        bytes calldata resultUriOrHash
    ) external;
}

interface IConsensusEngine {
    function finalize(bytes32 modelFingerprint, bytes32 harnessDigest) external;
    function challenge(bytes32 modelFingerprint, bytes32 resultHash) external payable;
}

interface IModelRegistry {
    function registerModel(
        string calldata name,
        bytes32 fingerprint,
        uint256 parameterCountB
    ) external;

    function confirmedScore(bytes32 fingerprint) external view returns (uint256 scoreBps, uint256 validatorCount);
}
