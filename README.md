Seedtag Codetest 2: Backend Engineer
====================================

![Tendrando Arms](http://vignette4.wikia.nocookie.net/starwars/images/c/cd/Tendrando_Arms.svg/revision/latest/scale-to-width-down/500?cb=20080311193640)

Beloved **General Lando Calrissian**,

We appreciate your work over all these years in Varn and Kessel for the New Republic. You have made a name for yourself for your skill creating droids and weaponry. That is why we need your help to finish the new battle droid *YVH* that still lacks the targeting module to attack.

The *YVH* modules have a sophisticated communication system between them via **API HTTP** requests.

The mission's objective is to develop a **HTTP endpoint** that receives **JSON** data and returns **JSON** data.

The vision module will send a **POST** request to ```/radar``` with the information from its environment. The radar module you develop should return the coordinates of the visible objective to attack.

The request body could be as follows:
```{"protocols":["avoid-mech"],"scan":[{"coordinates":{"x":0,"y":40},"enemies":{"type":"soldier","number":10}}]}```

  - ```protocols```: Protocol or list of protocols to be used to determine which of the following points should be attacked first.
  - ```scan```: List of extracted points from the vision module. It's an array of points with the number of targets in that position. It has the following sub-values:
      + ```coordinates``` : Coordinates ```x``` and ```y``` of the point.
      + ```enemies``` : Enemy type ```type``` and number ```number```. The suitable values for the type are **soldier** y **mech**.
      + (optional) ```allies``` : Number of allies on the position. If not present, means that no allies in the zone.

The answer should contain coordinates ```x``` and ```y``` and the next point to destroy.

An example of the response body for the previous example would be ```{"x":0,"y":40}```. Hence, our *YVH* combat droid would know which is the following element to destroy.

To determine the next point to destroy, follow the rules for each of the requested protocols.

Available protocols
-----------------------

 - **closest-enemies** : prioritize closest enemy point.
 - **furthest-enemies** : prioritize furthest enemy point.

 - **assist-allies** : priorityze enemy points with allies.
 - **avoid-crossfire** : do not attack enemy points with allies.

 - **prioritize-mech** : attach *mech* enemies if found. Otherwise, any other enemy type is valid.
 - **avoid-mech** : do not attack any *mech* enemies.

It's important to mention that several protocols could be provided in the request. As an example, if we receive the protocols **closest-enemies** and **assist-allies**, we should choose the closest point having allies present.

The protocols that will be supplied in the call will always be compatible with each other. You can assume that the module will not recieve the protocols **closest-enemies** and **furthest-enemies** in the same request.

Finally, it's important to note that targets above a distance of *100m* are considered too far to be attacked and should be ignored.

Additional considerations
----------------------------

Our intelligence forces obtain new information and strategies every day, so it's fundamental that the generated code is easy mantainable and extensible. To do that, good practises such as **object oriented programming** and **testing** should be applied.

Because of the importance of the mission for the New Republic, we have provided several test cases that will at least verify that the algorithm works correctly.

You should have ```curl``` installed and run the command ```./tests.sh``` in your machine.

Delivery
--------

After the mission is complete, it is a requirement to compress all source files within this repository in a zip file named ```<username-en-github>_codetest2_seedtag.zip``` and send it via email to ```alianza@seedtag.com```

Good luck, **may the Force be with you**.

# Seedtag Codetest 2: Backend Engineer - Solution

## Contents

* [Prerequisites](#prerequisites)
* [Deployment](#deployment)
* [Local development](#local-development)
* [Swagger UI](#swagger-ui)
* [Code style](#code-style)
* [License](#license)
* [Versioning](#versioning)
* [Acknowledgments](#acknowledgments)

## Prerequisites

### Python

You can use [pyenv](https://github.com/pyenv/pyenv) to cli multiple python interpreters. This project uses Python __
v3.11.X__

[Pyenv command examples](https://github.com/pyenv/pyenv/blob/master/COMMANDS.md)

### Poetry

Before installing any dependencies is recommended to create a Python virtual environment first.

#### Install

``` python3 -m pip install -U poetry ```

[More info](https://python-poetry.org/docs/#installation)

#### Usage

* Activate the virualenv run: ``poetry shell``
* Deactivate virtualenv: ``exit``
* Install all dependencies: ``poetry install``
* Install only production dependencies: ``poetry install --only main``

### Docker

#### Install

Install Docker using this [guide](https://docs.docker.com/engine/install/).

#### Post installation steps (optional)

Is recommended to add Docker to sudoers group in order to be able to execute docker commands without
sudo [more info](https://docs.docker.com/engine/install/linux-postinstall/).

### Kubectl

Learn how to install and configure ``kubectl`` with [this guide](https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/)

## Deployment

### K8s files

```plaintext
kubernetes/
├── dev
│    ├── autoscaler.yml
│    ├── deployment.yml
│    ├── namespace.yml
│    └── service.yml
└── prod
    ├── autoscaler.yml
    ├── deployment.yml
    ├── namespace.yml
    └── service.yml

```
**IMPORTANT**: In order to deploy this service you must create the namespace before. The required namespace config is defined in the ``namespace.yml`` files in each env folder.

### Manual

First, make sure you're in the correct cluster with this command:

```bash
kubectl config current-context
```

**IMPORTANT**: Use this command before applying any manifest because you may be deploying in the wrong cluster

You can deploy this service following these steps one by one. The files are duplicated for each environment ``dev/prod``

- API:
  - Deployment: ``kubectl apply -f kubernetes/<env>/deployment.yml``
  - Service: ``kubectl apply -f kubernetes/<env>/service.yml``
  - HPA: ``kubectl apply -f kubernetes/<env>/autoscaler.yml``
- Common:
  - Namespace: ``kubectl apply -f kubernetes/<env>/namespace.yml``

* ``env=<dev/prod>``

You can apply all of them with this command, but it can be error-prone:

```bash
for file in `find kubernetes/<env> -type f -name "*.yml"`; do kubectl apply -f $file; done
```

* ``env=<dev/prod>``

Then, restart the deployments with this command:

```bash
kubectl rollout restart deployment `grep -rnw 'kubernetes/<env>' -e 'deployment$' | grep deployment.yml | cut -d ":" -f 4 | sort -u` -n <namespace>
```

* ``namespace=<dev/prod>``

## Local development

### Makefile

There is a ``Makefile`` with the following recipes that may help in your local development process:

```plaintext
* clean                          Remove all build, test, coverage and Python artifacts
* clean-build                    Remove build artifacts
* clean-pyc                      Remove Python file artifacts
* clean-test                     Remove test and coverage artifacts
* lint                           Analyze code with flake8
* coverage                       Code coverage
* test                           Run tests with pytest
* requirements                   Install requirements (main only)
* requirements-dev               Install all requirements
* docker-build                   Build Docker image for the API service
* docker-run                     Run Docker image for the API service
```

### Local environment setup

If you have installed ``pyenv``, you can install a new interpreter with this:

```bash
pyenv global 3.11
```

If everything goes well, then you can create a virtualenv in your root project folder:

```bash
python3 -m venv env
```

Activate it and install the required dependencies:

```bash
. env/bin/activate
python3 -m pip install --upgrade pip poetry
python3 -m poetry install --no-root
```

Then you can test your local environment setup with some ``make`` recipes like this:

```bash
make test
```

Or this:

```bash
make coverage
```

If there is no error then you're ready to go.


## Swagger UI

If you have successfully built and run the project, you can check the API docs with [SwaggerUI](https://swagger.io/tools/swagger-ui/):

- ``/docs``
- ``/redoc``

## Code style

* This project follows the PEP8 coding style - [PEP8](https://www.python.org/dev/peps/pep-0008/)
* For the sake of convenience, there is an exception with the line length, extended to 120 characters. If this does not align with your code style standards, edit the ``setup.cfg`` file in the main project folder and remove the ``max-line-length`` line.

## License

This project is licensed under the MIT license - see the [LICENSE](LICENSE) file for details.

## Versioning

We use [SemVer](http://semver.org/) for versioning. The project is configured with [bump2version](https://pypi.org/project/bump2version/). When you bump a version for this project the tool changes the versioning for the ``pyproject.toml`` files and the Kubernetes for the prod environment. Also it's configured to push a new commit and tag with the version. Check the config in ``.bumpversion.cfg`` file.

## Acknowledgments

* Open source community
* [License chooser](https://choosealicense.com/)
* [Open Sourcing a Python Project the Right Way](https://jeffknupp.com/blog/2013/08/16/open-sourcing-a-python-project-the-right-way/)
* [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)

