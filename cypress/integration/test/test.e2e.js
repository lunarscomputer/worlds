/**
 *
 * This source code is licensed under the Apache-2.0 license found in the
 * LICENSE file in the root directory of this source tree.
 */

'use strict';

describe('Plex test page', () => {
  beforeEach(() => {
    cy.visit('/index.html', { timeout: 10000 });
  });

  it('should render the page heading', () => {
    cy.get('h1').should('be.visible').and('have.text', 'Worldly');
  });

  it('should list every Plex family in the family selector', () => {
    cy.get('#plex-family option').should('have.length.greaterThan', 1);
    cy.get('#plex-family option[value="Worldly Neue"]').should('exist');
    cy.get('#plex-family option[value="Worldly Mono"]').should('exist');
  });

  it('should apply Worldly Neue to the body', () => {
    cy.get('body').should('have.css', 'font-family').and('include', 'Worldly Neue');
  });

  it('should load an Worldly Neue font file', () => {
    cy.document().then((doc) =>
      cy.wrap(doc.fonts.ready).then(() => {
        const loaded = Array.from(doc.fonts).filter(
          (face) =>
            face.family.replace(/["']/g, '') === 'Worldly Neue' &&
            face.status === 'loaded'
        );
        expect(loaded, 'loaded Worldly Neue faces').to.have.length.greaterThan(0);
      })
    );
  });
});
