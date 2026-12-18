<#
.SYNOPSIS
PowerShell runner for standalone skill repository prj-radical-candor-feedback-pip.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/prj-radical-candor-feedback-pip'
)

$ErrorActionPreference = 'Stop'
$SkillId = '436'
$SkillSlug = 'prj-radical-candor-feedback-pip'
$RepoUrl = 'https://github.com/vbc-official/prj-radical-candor-feedback-pip.git'

$RequiredInputs = @(
    @{ Field = 'Observed Incidents'; Detail = '2-4 specific, dated examples of behaviors or missed deliverables.' },
    @{ Field = 'Expected Standard'; Detail = 'Role scorecard, level expectations, or team norms being missed.' },
    @{ Field = 'Prior Coaching History'; Detail = 'What feedback has already been given and how the employee responded.' },
    @{ Field = 'HR / Policy Constraints'; Detail = 'Required PIP duration, documentation rules, and HR review gates.' }
)
$Checklist = @(
    'SBI Feedback Prep Script for difficult 1:1 conversations.',
    'Written coaching follow-up summary template.',
    'Formal PIP document with measurable milestones, manager support plan, and HR sign-off.',
    'Weekly PIP progress tracker and closure decision template.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Delivering Direct, Kind Feedback and Fair Performance Improvement Plans'
            Category = 'Operations, Projects & Leadership'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
