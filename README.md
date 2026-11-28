# Endpoint and Authentication Security Study
Documentation-first academic security case study, based on two supplied coursework archives: `keylogger_project` and `xssbrute`.

## Endpoint security
The endpoint archive contains Python PDF-related files, PyInstaller specifications, build artifacts and logs. The main `keylogger.py` and `mail.py` sources are absent from the visible archive. No recovered keystrokes, executable payloads, delivery documents or collection/transmission code are published.

## Web authentication security
The web archive contains `login.php`, `panel.php`, `bruteforce.py`, two PDFs and a nested RAR. The three source files also occur in the smaller archive. The public edition discusses XSS and password-guessing risks and defenses, without publishing automated attack tooling or phishing files.

## Defensive study
- Endpoint monitoring: review unexpected processes, persistence and outbound connections; investigate suspicious input capture behavior in an authorized environment.
- Authentication: rate limiting, MFA, password hashing and generic error messages.
- XSS: context-aware output encoding and appropriate Content Security Policy.
- Incident response: isolate suspected systems, preserve evidence, and rotate exposed credentials from a trusted device.

No live tests or detection metrics are claimed. The two archives are grouped for portfolio organization; their original relationship is not verified. See [defensive simulation](defensive_simulation.py) for an illustrative offline example, not original coursework code.
