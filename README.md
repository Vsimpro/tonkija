# Tonkija
"Tonkija", (noun), is a Finnish word for someone who searches through trash, clutter, or unwanted materials to find useful items.

Personal library to simplify different scripting tasks on playwright/rustwright on various projects. 

> [!IMPORTANT]
> This is meant originally for my personal use, and is in early development.
> The happy userflows have been tested to work, but bugs may arise. 
> There likely will be breaking changes, beware!

## Usage

This program is currently not meant to be run as a standalone script. Instead, the idea is to import it into another framework and call the `main()` with the path.

When running with Tor, you can either use `sudo`/run as root, or usermod the current running user to be able to change the tor config with `sudo usermod -aG debian-tor <USER>`. This is because when an exception is hit, Tor manager will try to resolve the issue and rerun by acquiring a new circuit.

### The template
The templating system is taking inspiration from nuclei-templates. One template represents one task.

A template is a YAML file that tells Tonkija where to go, what to do, and what to pull from the page. There is two examples of the templates and their use in ./templates.

Example structure:
```yaml
source:
  name: "my-template"
  url:  "https://example.com"
  type: "website"

parser:
  key:
    css: "h1"
    type: Text

actions:
  - goto: "https://example.com"
  - wait: "h1"

configuration:
  headless: false

tor: false
```

#### source
Only url is actually required. name and type are there for future implentations, like storing and classifying.

#### parser

The whole parser block gets handed to selectorlib (https://github.com/scrapinghub/selectorlib). Tonkija returns the data key, so keep your rules under parser.data.

- css: the selector to grab.
- type: selectorlib type, such as Text. See selectorlib's docs for the rest (attributes, links, images...).

> [!WARNING]
> No `parser` or no `data`? Tonkija has nothing to hand back — `main.py` pulls the `data` key out of the parser result.


#### actions
Actions run from top to bottom.

- goto: "<url>", open a page.
- click: "<css selector>", click something on the page .
- fill: { selector: "<css>", value: "<text>" }, type into an input box.
- wait: "<css selector>", wait until the defined element is visible.
- sleep: { time: 2 }, sleep for N seconds. Int or float both work.
- javascript: "<js>", run console JS in the page.

```yaml
actions:
  - goto: "https://example.com/login"
  - fill:
      selector: "#username"
      value: "admin"
  - click: "button[type=submit]"
  - sleep:
      time: 2
  - wait: "#result"
```

> [!WARNING]
> If you define actions, Tonkija does not open source.url for you, you need a separate GOTO instruction.
> No actions block? Then it just opens source.url and grabs the HTML.


##### configuration
Optional: These get passed to the browser: viewport, headless, cookies, proxy. Defaults are headless: true and a 1920x1080 viewport.

#### tor
Boolean toggle to go through Tor or not. You'll need the permissions mentioned up in Usage (#usage).

